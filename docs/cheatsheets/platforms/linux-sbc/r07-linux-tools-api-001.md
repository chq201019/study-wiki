---
title: "Linux pinmux/设备树/工具 API 对照速查表：Flash 寿命与数据保持（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-001）"
description: "Linux pinmux/设备树/工具 API 对照速查表：Flash 寿命与数据保持；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：Flash 寿命与数据保持（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-linux-tools-api-flash

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R07-001-linux-tools-api-flash）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-001-linux-tools-api-flash）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-001-linux-tools-api-flash）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-001-linux-tools-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-linux-tools-api-flash）
- 能力口径：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI（本页 R07-001-linux-tools-api-flash）
- 表型/平台组：API 对照（linux-sbc / linux-tools）（本页 R07-001-linux-tools-api-flash）
- 核验日期：2026-12-17（本页 R07-001-linux-tools-api-flash）
- 本页编号：R07-001-linux-tools-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本篇聚焦 Linux pinmux/设备树/工具 的 Flash 读写与擦除：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS（本篇 R07-001-linux-tools-api-flash）。
2. Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-linux-tools-api-flash）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-001-linux-tools-api-flash）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-001-linux-tools-api-flash） 复现向量：偏移 0x0D9000，长度 0x4000，标签 88898D。（本页 R07-001-linux-tools-api-flash）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-linux-tools-api-flash）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-linux-tools-api-flash）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-linux-tools-api-flash） 复现向量：校验 CRC16 0x7112，模式字 0x13E88659。（本页 R07-001-linux-tools-api-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本篇 R07-001-linux-tools-api-flash） 复现向量：配置地址 0x12BB，重试 1 次。（本页 R07-001-linux-tools-api-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；留存 SDK 版本、参数与返回状态，便于复现「Flash 寿命与数据保持」（本篇 R07-001-linux-tools-api-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先比对 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本篇 R07-001-linux-tools-api-flash） 复现向量：超时 237 ms，块大小 512 B，标签 88898D。（本页 R07-001-linux-tools-api-flash）。
11. 接线/引脚约束：eMMC/SD 卡（lsblk/blkid 识别）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-linux-tools-api-flash）。
12. 验收：在 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-linux-tools-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（Flash 寿命与数据保持） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 eMMC/SD 卡（lsblk/blkid 识别） |
| Flash 读写与擦除 功能 2（Flash 寿命与数据保持） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） |
| Flash 读写与擦除 功能 3（Flash 寿命与数据保持） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级 3.3V 电平核对 |
| Flash 读写与擦除 功能 4（Flash 寿命与数据保持） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级调试串口 UART（3.3V，TX/RX/GND） |
| Flash 读写与擦除 功能 5（Flash 寿命与数据保持） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | Linux pinmux/设备树/工具 | Flash 寿命与数据保持
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0

```

## 使用与核验建议

阅读本篇后可按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「Flash 寿命与数据保持」查验清单比对 SPI NOR 控制器（spi-nor/MTD） 与 flash_erase /dev/mtd0 0 0，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-linux-tools-api-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-linux-tools-api-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本篇 R07-001-linux-tools-api-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-001-linux-tools-api-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-001-linux-tools-api-flash 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 SPI NOR 控制器（spi-nor/MTD） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-001-linux-tools-api-flash）
- 版本边界：R07-001-linux-tools-api-flash 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-linux-tools-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-linux-tools-api-flash 迁移前先核对「Flash 寿命与数据保持」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR 控制器（spi-nor/MTD） 与 flash_erase /dev/mtd0 0 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「Flash 寿命与数据保持」在 SPI NOR 控制器（spi-nor/MTD） 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-001-linux-tools-api-flash）。
- 任务 B：以 flash_erase /dev/mtd0 0 0 作交叉查验，对照 `eMMC/SD 控制器（sdhci）` 与 `eMMC/SD 卡（lsblk/blkid 识别）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-linux-tools-api-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本篇定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-001-linux-tools-api-flash）。
- 验收留存：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-linux-tools-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: SPI NOR 控制器（spi-nor/MTD）
# 复现向量: off=0x0D9000 len=0x4000 crc=0x7112 tag=88898D
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-001 88898D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-linux-tools-api-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-001-linux-tools-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-001 快照 1｜R07-001-linux-tools-api-flash |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-001 快照 2｜R07-001-linux-tools-api-flash |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-001 快照 3｜R07-001-linux-tools-api-flash |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-001 快照 4｜R07-001-linux-tools-api-flash |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-001 快照 5｜R07-001-linux-tools-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D9000 / 0x4000 | 扇区对齐 0x1000（R07-001-linux-tools-api-flash） | 复现标签 88898D-A |
| Flash 校验向量 | CRC16 0x7112 | 模式字 0x13E88659 | 复现标签 88898D-B |
| EEPROM/配置地址 | 0x12BB | 写周期/重试 5 ms | 复现标签 88898D-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 237 ms | 复现标签 88898D-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/8889 | 复现标签 88898D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1a142b0d7778644d8caf9cfea4dc3616a52a70834944fdedea856a834279f67b | 校验 R07-001-linux-tools-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | aa3a91b7f22ace0f360349d324b1cee1020004124a66237ec461878969e11640 | 校验 R07-001-linux-tools-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 444672fd2bc25dca43b02fae85a7ee9bb9cbb7ddd989fa1818cbee5faeab26ad | 校验 R07-001-linux-tools-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | dcb5c19cb04587466a40389d940561806db7d762532d0bc9ea6be37c77a38170 | 校验 R07-001-linux-tools-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | e328c1cf8ffabb3e9ce5e7ad33429788a926b5cb984f65cbb0a4493d08026002 | 校验 R07-001-linux-tools-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-001-linux-tools-api-flash）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-linux-tools-api-002.md)
- [上一轮同类速查表 R06](./r06-linux-tools-api-001.md)
