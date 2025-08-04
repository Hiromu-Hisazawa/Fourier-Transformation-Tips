'''
whitenoize_sample01.py
Pythonを用いてホワイトノイズを作成，検証してみる短いコード
このノイズは初期設定では平均が0で，-1から1の間の値をとる
Introduction.md内でコードと出力結果の一部(whitenoize_sample**)を参照している．

build
* whitenoize_sample01.png: 二次元空間上でノイズを作成し，それをカラーマップで表示したもの．
* whitenoize_sample02.png: 01で作成したノイズを64回計算し，ACFを計算したもの
* whitenoize_sample03.png: 01で作成したノイズに対し，フーリエ変換をしたもの

'''
# Numpy, matplotlibインポート
import numpy as np
import matplotlib.pyplot as plt

# 定数，ファイル名の設定
mean = 0
n_width = 1
ND = 32
fname = "whitenoize_sample"

'''
関数：２次元空間上でランダムノイズを作成
args:
    mean:ノイズの平均値
    n_width:ノイズ幅(最大振幅)
    ND:グリッドのピクセル数

return:
    c: 生成したノイズを含む組成分布
'''
def random_n():
    c = mean + n_width * (2.0 * np.random.rand(ND, ND) - 1.0)
    return c

c = random_n()

# ここから先はグラフとして表す用
x, y = np.mgrid[0:ND, 0:ND]
fig = plt.pcolormesh(x, y, c, cmap='jet',vmin=-1, vmax=1)
plt.gca().set_aspect('equal', adjustable='box') #アスペクト比を1に設定．
plt.xlabel("X axis / nm") # X軸の軸タイトル
plt.ylabel("Y axis / nm") # Y軸の軸タイトル
plt.colorbar() # カラーバーの描写
plt.savefig('{}01.png'.format(fname))
plt.show()

# 自己相関(ACF)の計算
'''
関数：２次元空間上の自己相関関数を計算
args:
    mean:ノイズの平均値
    n_width:ノイズ幅(最大振幅)
    ND:グリッドのピクセル数

return:
    ACF: 生成したノイズを含む組成分布
'''

def acf(cc):
    c_mean = np.mean(cc)
    c_STD = np.std(cc)
    array = np.zeros(cc.shape)
    for i in range(cc.shape[0]):
        for j in range(cc.shape[1]):
            array += (np.roll(np.roll(cc, -j, 1), -i, 0)-c_mean*np.ones(cc.shape))\
                  * (cc -c_mean * np.ones(cc.shape)) 
    return array / array.size / c_STD / c_STD

ACF = acf(c)

fig = plt.pcolormesh(x, y, ACF, cmap='gray',vmin=0, vmax=np.max(ACF))
plt.gca().set_aspect('equal', adjustable='box') #アスペクト比を1に設定．
plt.xlabel("tau x") # X軸の軸タイトル
plt.ylabel("tau y") # Y軸の軸タイトル
plt.colorbar() # カラーバーの描写
plt.savefig('{}02.png'.format(fname))
plt.show()