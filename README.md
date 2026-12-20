# 鹰眼地图 · 地区路网

[33 个地区下载目录](CATALOG.md) · [SHA-256](SHA256SUMS.txt) · [路网 v1 原文件](https://github.com/SilasMead/eagle3-maps/releases/tag/v1) · [鹰眼地图 12.0.0](https://github.com/SilasMead/eagle3-hud/releases/tag/v12.0.0) · [狐桌面](https://github.com/SilasMead/FoxDesktop)

33 份 EG3N 二进制路网共 876,360,805 字节，包含 7,780,484 条道路记录。按实际可用文件列出地区，不表示覆盖所有地区或完整道路。下载目录逐项链接已有 v1 资产，旧 app-v1 安装包属于不同版本。分享版不需要使用旧安装脚本。

## 取得和验证

优先在分享版点“下载地图”，选择所在地区。也可从目录按地区下载，保留原始文件名，在电脑上用 shasum -a 256 文件名 或 Windows PowerShell 的 Get-FileHash -Algorithm SHA256 计算摘要，与本仓库清单比对。所有文件齐全时进入同一目录运行下列命令。

~~~sh
shasum -a 256 -c SHA256SUMS.txt
python3 verify.py .
~~~

下载后直接打开的是示例位置。点定位并授权后才显示当前设备的定位，离线数据不含实时路况、封路或施工信息。需要地图的设备应在恢复出厂前保留副本。详细路径、导入方式与故障排查见[分享版指南](https://github.com/SilasMead/eagle3-hud/tree/main/share)。

## 格式和来源

文件使用小端。开头为 EG3N、两个 32 位浮点中心坐标、两个 32 位整数道路数与名称数。名称表为 32 位长度和 UTF-8 字节。每条道路含 1 字节类型、4 字节名称索引、4 字节点数以及连续的 float32 纬经度对。尾部有信号灯、路口、示例轨迹三组点串。坐标系为 WGS-84。当前分享版重点使用道路图层，不提供实时路线规划。更新地图需重新生成校验表并同步客户端 Catalog.java。

路网数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。道路筛选、名称整理和二进制编码构成加工步骤。发布衍生数据库时请保留署名及相应许可。代码许可不替代数据许可。未核实各省原始提取日期，不承诺道路新鲜度。
