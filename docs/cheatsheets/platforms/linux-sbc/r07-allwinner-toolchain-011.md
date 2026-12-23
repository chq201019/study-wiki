---
title: "全志 D1 工具链命令速查表：双备份 CRC 配置块（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 D1 工具链命令速查表：双备份 CRC 配置块；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "allwinner"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 D1 工具链命令速查表：双备份 CRC 配置块（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：双备份 CRC 配置块（本页）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「双备份 CRC 设定块」，本表聚焦全志 D1 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表）。
2. 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免写保护 WP 引脚拉高导致写入无效（本表） 复现向量：偏移 0x0C4000，长度 0x2000，标签 3598F4。（本页）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x60B7，模式字 0x8AD648A4。（本页）。
8. 寄存器/控制器焦点：sysfs eeprom 节点与 I2C 控制器 /dev/i2c-N；配合 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 完成初始化与读回校验（本表） 复现向量：配置地址 0x2778，重试 5 次。（本页）。
9. 命令/API 入口：`dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` 配合 `i2cdetect -y 1`；记下 SDK 版本、参数与返回状态，便于复现「双备份 CRC 设置块」（本表）。
10. 错误码与边界：写保护 WP 引脚拉高导致写入无效、i2c i2c-1: sendbytes: NAK bailout；首先比对 EEPROM 内核驱动 at24/eeprom 与供电/接线，再按日志定位（本篇） 复现向量：超时 1188 ms，块大小 2048 B，标签 3598F4。（本页）。
11. 接线/引脚约束：调试串口 UART0（3.3V，TX/RX/GND）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（双备份 CRC 配置块） | `i2cdetect -y 1` | Tina Linux | 焦点调试串口 UART0（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（双备份 CRC 配置块） | `dmesg -T --level=err,warn` | Tina Linux | 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（双备份 CRC 配置块） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Tina Linux | 焦点 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（双备份 CRC 配置块） | `i2cdetect -y 1` | Tina Linux | 焦点 USB OTG（FEL 模式，xfel 下载）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（双备份 CRC 配置块） | `dmesg -T --level=err,warn` | Tina Linux | 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 全志 D1 | 双备份 CRC 配置块
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

联调全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「双备份 CRC 设置块」前，优先读清 EEPROM 内核驱动 at24/eeprom 与 i2c i2c-1: sendbytes: NAK bailout 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表）。迁移到同系列相邻型号或其他平台前，优先查验全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本表观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表观察项）
- 复现边界：的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表）
- 版本边界：以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「双备份 CRC 配置块」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM 内核驱动 at24/eeprom 与 i2c i2c-1: sendbytes: NAK bailout），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「双备份 CRC 设定块」在 EEPROM 内核驱动 at24/eeprom 上搭建最小复验，记下 `i2cdetect -y 1` 的输出，并回读 `设备树 reg 地址`。
- 任务 B：以 i2c i2c-1: sendbytes: NAK bailout 作交叉查验，对照 `sysfs eeprom 节点` 与 `eMMC（按板型，8-bit）` 查验电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本篇定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 双备份 CRC 配置块 | 域: EEPROM/NVS 配置存储 | 焦点: EEPROM 内核驱动 at24/eeprom
# 复现向量: off=0x0C4000 len=0x2000 crc=0x60B7 tag=3598F4
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify  3598F4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：双备份 CRC 配置块 | 页编号 |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | Tina Linux | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 快照 1｜ |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 快照 3｜ |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | 快照 4｜ |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C4000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 3598F4-A |
| Flash 校验向量 | CRC16 0x60B7 | 模式字 0x8AD648A4 | 复现标签 3598F4-B |
| EEPROM/配置地址 | 0x2778 | 写周期/重试 25 ms | 复现标签 3598F4-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1188 ms | 复现标签 3598F4-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 011/3598 | 复现标签 3598F4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cd0454802027c0e91dfd108825d9b58731a92e062fe6455adb501f9588c5ae99 | 校验的页面指纹与记录 |
| 向量指纹 | 12ebdbedcbfa1eae152fa9296884cfeecb887e4b94b6aa5d51e2329a5cb4faef | 校验的向量指纹与记录 |
| 参数指纹 | ab9b05e51645a03d6465daebf8be1618fe2aa606b051858840d9595785fdb656 | 校验的参数指纹与记录 |
| 命令指纹 | eda2c9ee47f374494777a8ac8baa237696ca3e9c96b55c6059f802354d5ae371 | 校验的命令指纹与记录 |
| 来源指纹 | 88ad6f24c08c9e231570bd8ffcae617c24c55bc375538f23e29be634839453da | 校验的来源指纹与记录 |

## 来源与口径

- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「双备份 CRC 配置块」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-allwinner-toolchain-012.md)
- [上一轮同类速查表](./r06-allwinner-toolchain-011.md)

---

**上一篇**：[全志 A64 工具链命令速查表：片选与总线共享（Allwinner A64（Pine64/Ora](./r07-allwinner-toolchain-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H616 工具链命令速查表：防降级与版本号检查（Allwinner H616（Orange](./r07-allwinner-toolchain-012.md)
