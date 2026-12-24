---
title: "全志 H3/H6/A64/D1 工具链命令速查表：查找 GPIO 名（MangoPi MQ-R (D1)）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：查找 GPIO 名；适用 MangoPi MQ-R (D1) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / MangoPi MQ-R (D1) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：查找 GPIO 名（MangoPi MQ-R (D1)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：MangoPi MQ-R (D1)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MangoPi MQ-R (D1)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查找 GPIO 名**：命令 `gpiofind GPIO17`；适用/版本：libgpiod v2.x；说明：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`。
2. **模块编译加载** — 执行 `make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`（Linux 内核头文件）；操作要点：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe；执行前确认端口/目标/权限与环境变量。
3. **串口配置/监控**：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；版本边界：termios / coreutils；备注：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；失败时先看首个 error/日志，不要反复盲目重试。
4. **读取 GPIO**：命令 `gpioget gpiochip0 17`；适用/版本：libgpiod v2.x（较新语法）；说明：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`。
5. **I2C 扫描** — 执行 `i2cdetect -y 1`（i2c-tools 4.3）；操作要点：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；执行前确认端口/目标/权限与环境变量。
6. **USB/串口权限**：`sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`；版本边界：Linux；备注：重新登录生效；udev 规则；不要长期 root 运行应用；失败时先看首个 error/日志，不要反复盲目重试。
7. **设置 GPIO 输出**：命令 `gpioset gpiochip0 17=1`；适用/版本：libgpiod v2.x；说明：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本。
8. **镜像写卡** — 执行 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`（coreutils）；操作要点：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher；执行前确认端口/目标/权限与环境变量。
9. **SSH/SCP 传输**：`ssh pi@192.168.1.50 && scp app user@host:/home/user/`；版本边界：OpenSSH 9.x；备注：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改；失败时先看首个 error/日志，不要反复盲目重试。
10. **树莓派供电/降频状态**：命令 `vcgencmd get_throttled && vcgencmd measure_volts`；适用/版本：Raspberry Pi OS；说明：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热。
11. **I2C 读写** — 执行 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`（i2c-tools 4.3）；操作要点：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查；执行前确认端口/目标/权限与环境变量。
12. **按树莓派启用 I2C/SPI**：`sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`；版本边界：raspi-config（Raspberry Pi OS）；备注：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查找 GPIO 名 | gpiofind GPIO17 | libgpiod v2.x | 按 line name 查找 chip/offset；设备树未命名则查 'gpioinfo' |
| 模块编译加载 | make -C /lib/modules/\$(uname -r)/build M=\$PWD modules && sudo insmod mydrv.ko && dmesg \| tail | Linux 内核头文件 | 内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe |
| 串口配置/监控 | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0 | termios / coreutils | 释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL |
| 读取 GPIO | gpioget gpiochip0 17 | libgpiod v2.x（较新语法） | 旧版 libgpiod v1 语法为 'gpioget gpiochip0 17' 类似，v2 需 'gpioget -c gpiochip0 17'；先 'gpioget --version' |
| I2C 扫描 | i2cdetect -y 1 | i2c-tools 4.3 | 需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组 |
| USB/串口权限 | sudo usermod -aG dialout,i2c,spi,gpio \$USER && newgrp dialout | Linux | 重新登录生效；udev 规则；不要长期 root 运行应用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 常用命令片段（按本表顺序执行）
# 查找 GPIO 名 | libgpiod v2.x
gpiofind GPIO17
# 模块编译加载 | Linux 内核头文件
make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail
# 串口配置/监控 | termios / coreutils
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0
# 读取 GPIO | libgpiod v2.x（较新语法）
gpioget gpiochip0 17
# I2C 扫描 | i2c-tools 4.3
i2cdetect -y 1
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立全志 H3/H6/A64/D1「查找 GPIO 名」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MangoPi MQ-R (D1) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`。
- 边界条件：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「查找 GPIO 名」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查找 GPIO 名」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-allwinner-toolchain-006](./r01-allwinner-toolchain-006.md)

---

**上一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：USB/串口权限（Pine64 A64-LTS](./r01-allwinner-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：I2C 读写（Allwinner D1 · R](./r01-allwinner-toolchain-010.md)
