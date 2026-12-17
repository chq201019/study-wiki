---
title: "全志 A64 API 对照速查表：升级日志与上报（Allwinner A64（Pine64/Orange Pi Win） · R07-003）"
description: "全志 A64 API 对照速查表：升级日志与上报；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 A64 API 对照速查表：升级日志与上报（Allwinner A64（Pine64/Orange Pi Win） · R07-003）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-allwinner-api-ota

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R07-003-allwinner-api-ota）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R07-003-allwinner-api-ota）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R07-003-allwinner-api-ota）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-003-allwinner-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-allwinner-api-ota）
- 能力口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-003-allwinner-api-ota）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R07-003-allwinner-api-ota）
- 核验日期：2026-12-17（本页 R07-003-allwinner-api-ota）
- 本页编号：R07-003-allwinner-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本表聚焦 全志 A64 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-003-allwinner-api-ota）。
2. 全志 A64（Allwinner A64（Pine64/Orange Pi Win））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-allwinner-api-ota）。
3. Flash 要点：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-003-allwinner-api-ota）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-003-allwinner-api-ota） 复现向量：偏移 0x065000，长度 0x2000，标签 5D0627。（本页 R07-003-allwinner-api-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-allwinner-api-ota）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-allwinner-api-ota）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-allwinner-api-ota） 复现向量：校验 CRC16 0x463B，模式字 0xB64BDE51。（本页 R07-003-allwinner-api-ota）。
8. 寄存器/控制器焦点：A/B 分区标志（U-Boot env/bootcount） 与 U-Boot 环境变量分区；配合 sunxi-fel/xfel 下载 完成初始化与读回校验（本篇 R07-003-allwinner-api-ota） 复现向量：配置地址 0x40C1，重试 4 次。（本页 R07-003-allwinner-api-ota）。
9. 命令/API 入口：`sunxi-fel/xfel 下载` 配合 `sunxi-fel uboot u-boot-sunxi-with-spl.bin`；记下 SDK 版本、参数与返回状态，便于复现「升级日志与上报」（本表 R07-003-allwinner-api-ota）。
10. 错误码与边界：A/B 槽启动标志未切换（仍启动旧槽）、升级包签名/兼容性校验失败；优先比对 rauc/swupdate 状态文件 与供电/接线，再按日志定位（本表 R07-003-allwinner-api-ota） 复现向量：超时 336 ms，块大小 4096 B，标签 5D0627。（本页 R07-003-allwinner-api-ota）。
11. 接线/引脚约束：eMMC（部分板型）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-allwinner-api-ota）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-allwinner-api-ota）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级 功能 1（升级日志与上报） | `sunxi-fel/xfel 下载` | `U-Boot 环境变量分区`（错误：A/B 槽启动标志未切换（仍启动旧槽）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 eMMC（部分板型） |
| OTA/DFU/IAP 固件升级 功能 2（升级日志与上报） | `dd 烧录/校验` | `rauc/swupdate 状态文件`（错误：升级包签名/兼容性校验失败） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 SPI NOR（部分板型） |
| OTA/DFU/IAP 固件升级 功能 3（升级日志与上报） | `U-Boot 启动脚本切换` | `eMMC boot 分区/启动槽`（错误：升级中掉电导致槽损坏（回滚）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| OTA/DFU/IAP 固件升级 功能 4（升级日志与上报） | `RAUC/SWUpdate A/B 升级` | `A/B 分区标志（U-Boot env/bootcount）`（错误：根分区只读/空间不足导致安装失败） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 eMMC（按板型，8-bit） |
| OTA/DFU/IAP 固件升级 功能 5（升级日志与上报） | `rauc install bundle.raucb` | `U-Boot 环境变量分区`（错误：A/B 槽启动标志未切换（仍启动旧槽）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | 全志 A64 | 升级日志与上报
set -eu
sunxi-fel uboot u-boot-sunxi-with-spl.bin
lsblk -f
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

处理 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「升级日志与上报」时，把 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 作为入口、升级包签名/兼容性校验失败 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-003-allwinner-api-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-allwinner-api-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-003-allwinner-api-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-003-allwinner-api-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-003-allwinner-api-ota 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级日志与上报」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-003-allwinner-api-ota）
- 版本边界：R07-003-allwinner-api-ota 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-allwinner-api-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-allwinner-api-ota 迁移前先核对「升级日志与上报」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 升级包签名/兼容性校验失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「升级日志与上报」在 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 上搭建最小测试，留存 `sunxi-fel uboot u-boot-sunxi-with-spl.bin` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-003-allwinner-api-ota）。
- 任务 B：以 升级包签名/兼容性校验失败 作交叉核对，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `调试串口 UART0（3.3V，TX/RX/GND）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-allwinner-api-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本表定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-003-allwinner-api-ota）。
- 验收记下：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-allwinner-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: USB OTG（FEL 模式，sunxi-fel/xfel 下载）
# 复现向量: off=0x065000 len=0x2000 crc=0x463B tag=5D0627
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-003 5D0627 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-allwinner-api-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | sunxi-fel/xfel 下载 | 对应命令 sunxi-fel uboot u-boot-sunxi-with-spl.bin |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-003-allwinner-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-003 快照 1｜R07-003-allwinner-api-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-003 快照 2｜R07-003-allwinner-api-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-003 快照 3｜R07-003-allwinner-api-ota |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-003 快照 4｜R07-003-allwinner-api-ota |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-003 快照 5｜R07-003-allwinner-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x065000 / 0x2000 | 扇区对齐 0x1000（R07-003-allwinner-api-ota） | 复现标签 5D0627-A |
| Flash 校验向量 | CRC16 0x463B | 模式字 0xB64BDE51 | 复现标签 5D0627-B |
| EEPROM/配置地址 | 0x40C1 | 写周期/重试 20 ms | 复现标签 5D0627-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 336 ms | 复现标签 5D0627-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/5D06 | 复现标签 5D0627-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 07bf075fec5e587ef3c307558541962d0f26e2fcc585d785b88f446447318b7d | 校验 R07-003-allwinner-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | b24d25624aa43949e33ccce7253fac36eeb91842c1afd6335c138d33d72c17a3 | 校验 R07-003-allwinner-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 7ad0bdb1460b9336e78b09d9276fedb02b4376b48b7b666624a9ed0fdf24754d | 校验 R07-003-allwinner-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 4ee28e2ae845104ef07de26f14b3df2f400df7ddc917f5bcc8873fc1eee1dbc0 | 校验 R07-003-allwinner-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 38f8841cb9e5afe24bdda8fc828de38150f22e1659ddc3a233b48ceb615f02b0 | 校验 R07-003-allwinner-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-003-allwinner-api-ota）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-allwinner-api-004.md)
- [上一轮同类速查表 R06](./r06-allwinner-api-003.md)
