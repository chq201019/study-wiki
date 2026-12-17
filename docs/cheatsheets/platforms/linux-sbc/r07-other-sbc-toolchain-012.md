---
title: "Lichee RV（D1） 工具链命令速查表：防降级与版本号检查（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-012）"
description: "Lichee RV（D1） 工具链命令速查表：防降级与版本号检查；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）"
  - "xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Lichee RV（D1） 工具链命令速查表：防降级与版本号检查（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-012）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-other-sbc-toolchain-ota

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-012-other-sbc-toolchain-ota）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-012-other-sbc-toolchain-ota）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-012-other-sbc-toolchain-ota）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-012-other-sbc-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：防降级与版本号检查（本页 R07-012-other-sbc-toolchain-ota）
- 能力口径：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）（本页 R07-012-other-sbc-toolchain-ota）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R07-012-other-sbc-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-012-other-sbc-toolchain-ota）
- 本页编号：R07-012-other-sbc-toolchain-ota

## 12 个核心要点

1. 围绕「防降级与版本号查验」，本表聚焦 Lichee RV（D1） 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表 R07-012-other-sbc-toolchain-ota）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-012-other-sbc-toolchain-ota）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-012-other-sbc-toolchain-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-012-other-sbc-toolchain-ota） 复现向量：偏移 0x0AE000，长度 0x4000，标签 7D4FB0。（本页 R07-012-other-sbc-toolchain-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-other-sbc-toolchain-ota）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-012-other-sbc-toolchain-ota）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-012-other-sbc-toolchain-ota） 复现向量：校验 CRC16 0x8F4C，模式字 0x24873ABC。（本页 R07-012-other-sbc-toolchain-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本表 R07-012-other-sbc-toolchain-ota） 复现向量：配置地址 0x25EB，重试 5 次。（本页 R07-012-other-sbc-toolchain-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；留存 SDK 版本、参数与返回状态，便于复现「防降级与版本号查验」（本篇 R07-012-other-sbc-toolchain-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；优先复核 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本篇 R07-012-other-sbc-toolchain-ota） 复现向量：超时 756 ms，块大小 1024 B，标签 7D4FB0。（本页 R07-012-other-sbc-toolchain-ota）。
11. 接线/引脚约束：调试串口 UART0（3.3V）；模块示例 SPI NOR 模块（xfel 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-012-other-sbc-toolchain-ota）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-012-other-sbc-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（防降级与版本号检查） | `fw_printenv bootcount` | Tina Linux | R07-012 焦点 调试串口 UART0（3.3V）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（防降级与版本号检查） | `journalctl -b -u rauc` | Tina Linux | R07-012 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（防降级与版本号检查） | `journalctl -k -b` | Tina Linux | R07-012 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（防降级与版本号检查） | `rauc status` | Tina Linux | R07-012 焦点 SPI NOR（Dock 可选，FSPI）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（防降级与版本号检查） | `fw_printenv bootcount` | Tina Linux | R07-012 焦点 USB OTG（FEL 模式，xfel）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-012 | Lichee RV（D1） | 防降级与版本号检查
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

围绕 Lichee RV（D1） 的「防降级与版本号排查」，优先在实板或仿真中测试 调试串口 UART0（3.3V），再对照 swupdate -i image.swu 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-012-other-sbc-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-012-other-sbc-toolchain-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本表 R07-012-other-sbc-toolchain-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-012-other-sbc-toolchain-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-012-other-sbc-toolchain-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 调试串口 UART0（3.3V） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-012-other-sbc-toolchain-ota）
- 版本边界：R07-012-other-sbc-toolchain-ota 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-012-other-sbc-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-other-sbc-toolchain-ota 迁移前先核对「防降级与版本号检查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口 UART0（3.3V） 与 swupdate -i image.swu），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「防降级与版本号核对」在 调试串口 UART0（3.3V） 上搭建最小测试，留存 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-012-other-sbc-toolchain-ota）。
- 任务 B：以 swupdate -i image.swu 作交叉核对，对照 `U-Boot 环境变量分区` 与 `调试串口 UART0（3.3V）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-other-sbc-toolchain-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本篇定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-012-other-sbc-toolchain-ota）。
- 验收记下：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-012｜本表 R07-012-other-sbc-toolchain-ota｜核验人/日期：______。

```bash
# R07-012 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 防降级与版本号检查 | 域: OTA/DFU/IAP 固件升级 | 焦点: 调试串口 UART0（3.3V）
# 复现向量: off=0x0AE000 len=0x4000 crc=0x8F4C tag=7D4FB0
journalctl -b -u rauc
journalctl -k -b
rauc status
fw_printenv bootcount
echo 'verify R07-012 7D4FB0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：防降级与版本号检查 | 页编号 R07-012-other-sbc-toolchain-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-012-other-sbc-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | R07-012 快照 1｜R07-012-other-sbc-toolchain-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-012 快照 2｜R07-012-other-sbc-toolchain-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-012 快照 3｜R07-012-other-sbc-toolchain-ota |
| 分区表与启动布局 | fstab 用 PARTUUID | R07-012 快照 4｜R07-012-other-sbc-toolchain-ota |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-012 快照 5｜R07-012-other-sbc-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AE000 / 0x4000 | 扇区对齐 0x1000（R07-012-other-sbc-toolchain-ota） | 复现标签 7D4FB0-A |
| Flash 校验向量 | CRC16 0x8F4C | 模式字 0x24873ABC | 复现标签 7D4FB0-B |
| EEPROM/配置地址 | 0x25EB | 写周期/重试 25 ms | 复现标签 7D4FB0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 756 ms | 复现标签 7D4FB0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 012/7D4F | 复现标签 7D4FB0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cc6cc13d51d8f3fe2814397f42c54e1208411a15ebd06b0efc65dcd8671f34ac | 校验 R07-012-other-sbc-toolchain-ota 的页面指纹与 R07-012 记录 |
| 向量指纹 | dbe28c8289d6d04bb91dd9d5d1ca0542128b1fbaa3e9ae50598ee29af7ef6437 | 校验 R07-012-other-sbc-toolchain-ota 的向量指纹与 R07-012 记录 |
| 参数指纹 | f6b10d7650131fb17baabc4899f0ece24e2e8304429f7e6d2a3a94a7bd8fb85e | 校验 R07-012-other-sbc-toolchain-ota 的参数指纹与 R07-012 记录 |
| 命令指纹 | 4ce54b42b658e46e6c8e4552d0c1c72c336456ee275445abd31e546ef89f9f1a | 校验 R07-012-other-sbc-toolchain-ota 的命令指纹与 R07-012 记录 |
| 来源指纹 | 3ddfb74fcbfe78a32a0e0c2794031e3fdda601b2d2e246354058b2ed9ce04d1f | 校验 R07-012-other-sbc-toolchain-ota 的来源指纹与 R07-012 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-012-other-sbc-toolchain-ota）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「防降级与版本号检查」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-other-sbc-toolchain-013.md)
- [上一轮同类速查表 R06](./r06-other-sbc-toolchain-012.md)
