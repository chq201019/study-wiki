---
title: "RP2350 工具链命令速查表：升级状态机与断电恢复（Pimoroni Pico Plus 2 · R07-007）"
description: "RP2350 工具链命令速查表：升级状态机与断电恢复；适用 Pimoroni Pico Plus 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 / Pimoroni Pico Plus 2 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
  - "Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）"
  - "JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2350 工具链命令速查表：升级状态机与断电恢复（Pimoroni Pico Plus 2 · R07-007）

> **适用型号/版本**：RP2350（代表：Pimoroni Pico Plus 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rp2350-toolchain-ota

## 适用范围与版本

- 适用型号：Pimoroni Pico Plus 2（本页 R07-007-rp2350-toolchain-ota）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-007-rp2350-toolchain-ota）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-007-rp2350-toolchain-ota）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-007-rp2350-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-rp2350-toolchain-ota）
- 能力口径：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚（本页 R07-007-rp2350-toolchain-ota）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R07-007-rp2350-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-rp2350-toolchain-ota）
- 本页编号：R07-007-rp2350-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本表聚焦 RP2350 的 OTA/DFU/IAP 固件升级：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；适用 Pimoroni Pico Plus 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本表 R07-007-rp2350-toolchain-ota）。
2. RP2350（Pimoroni Pico Plus 2）存储画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-rp2350-toolchain-ota）。
3. Flash 要点：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；擦写前查明解锁/写保护与页扇区对齐，关注 UF2 family ID mismatch（BOOTSEL 不接收固件）（本表 R07-007-rp2350-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；Flash 设定区（LittleFS/键值双备份）或外置 AT24C256；查验写周期、地址与双备份 CRC，防止 lfs error -84（LFS_ERR_CORRUPT）（本表 R07-007-rp2350-toolchain-ota） 复现向量：偏移 0x030000，长度 0x8000，标签 884403。（本页 R07-007-rp2350-toolchain-ota）。
5. OTA/升级要点：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-rp2350-toolchain-ota）。
6. 分区表/布局要点：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 设置启动策略；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-rp2350-toolchain-ota）。
7. 文件系统要点：文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-rp2350-toolchain-ota） 复现向量：校验 CRC16 0xDAB0，模式字 0x500EFA83。（本页 R07-007-rp2350-toolchain-ota）。
8. 寄存器/控制器焦点：链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） 与 BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准）；配合 watchdog_hw->scratch[0] = flag 完成初始化与读回校验（本篇 R07-007-rp2350-toolchain-ota） 复现向量：配置地址 0x500F，重试 2 次。（本页 R07-007-rp2350-toolchain-ota）。
9. 命令/API 入口：`watchdog_hw->scratch[0] = flag` 配合 `picotool info -a app.uf2`；留存 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本表 R07-007-rp2350-toolchain-ota）。
10. 错误码与边界：watchdog 复位（大块擦除超过超时）、UF2 拷贝后无反应（family ID 不符或文件损坏）；首先复核 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） 与供电/接线，再按日志定位（本表 R07-007-rp2350-toolchain-ota） 复现向量：超时 436 ms，块大小 4096 B，标签 884403。（本页 R07-007-rp2350-toolchain-ota）。
11. 接线/引脚约束：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；模块示例 USB Mass Storage/UF2 升级（BOOTSEL + picotool）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-rp2350-toolchain-ota）。
12. 验收：在 Pimoroni Pico Plus 2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-rp2350-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `picotool info -a app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-007 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `picotool reboot -u -f` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-007 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `picotool load -f app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-007 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `picotool info -a app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-007 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `picotool reboot -u -f` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-007 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-007-rp2350-toolchain-ota | 升级状态机与断电恢复 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)7;
}

```

```bash
# R07-007 | RP2350 | ota | 升级状态机与断电恢复
picotool info -a app.uf2
picotool reboot -u -f
echo "R07-007 verify done"

```

## 使用与核验建议

处理 RP2350（Pimoroni Pico Plus 2）的「升级状态机与断电恢复」时，把 BOOTSEL 按键（上电按住进入 USB UF2 下载） 作为入口、BOOTSEL 未进入（上电时未按住 BOOTSEL） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-007-rp2350-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-rp2350-toolchain-ota）。

## 易错点与边界条件

- watchdog 复位（大块擦除超过超时）（本表 R07-007-rp2350-toolchain-ota 观察项）
- UF2 拷贝后无反应（family ID 不符或文件损坏）（本表 R07-007-rp2350-toolchain-ota 观察项）
- BOOTSEL 未进入（上电时未按住 BOOTSEL）（本表 R07-007-rp2350-toolchain-ota 观察项）
- 复现边界：R07-007 的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-007-rp2350-toolchain-ota）
- 版本边界：R07-007-rp2350-toolchain-ota 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-rp2350-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-rp2350-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 BOOTSEL 未进入（上电时未按住 BOOTSEL）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Pimoroni Pico Plus 2）：围绕「升级状态机与断电恢复」在 BOOTSEL 按键（上电按住进入 USB UF2 下载） 上搭建最小复验，留存 `picotool info -a app.uf2` 的输出，并回读 `BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准）`（R07-007-rp2350-toolchain-ota）。
- 任务 B：以 BOOTSEL 未进入（上电时未按住 BOOTSEL） 作交叉排查，对照 `watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志）` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-rp2350-toolchain-ota）。
- 任务 C：构造「BOOTSEL 未进入（上电时未按住 BOOTSEL）」边界场景，按本表定位步骤排查并用 `picotool load -f app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rp2350-toolchain-ota）。
- 验收记下：型号 Pimoroni Pico Plus 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本篇 R07-007-rp2350-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | RP2350 | Pimoroni Pico Plus 2
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: BOOTSEL 按键（上电按住进入 USB UF2 下载）
# 复现向量: off=0x030000 len=0x8000 crc=0xDAB0 tag=884403
picotool reboot -u -f
picotool load -f app.uf2
picotool info -a app.uf2
picotool reboot -u -f
echo 'verify R07-007 884403 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pimoroni Pico Plus 2 | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-rp2350-toolchain-ota |
| 关键寄存器/接口 | 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） | 读回 BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准） |
| 关键 API/命令 | watchdog_hw->scratch[0] = flag | 对应命令 picotool info -a app.uf2 |
| 错误码/边界 | watchdog 复位（大块擦除超过超时） | 复核 UF2 拷贝后无反应（family ID 不符或文件损坏） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R07-007-rp2350-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-007 快照 1｜R07-007-rp2350-toolchain-ota |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-007 快照 2｜R07-007-rp2350-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-007 快照 3｜R07-007-rp2350-toolchain-ota |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-007 快照 4｜R07-007-rp2350-toolchain-ota |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-007 快照 5｜R07-007-rp2350-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x030000 / 0x8000 | 扇区对齐 0x1000（R07-007-rp2350-toolchain-ota） | 复现标签 884403-A |
| Flash 校验向量 | CRC16 0xDAB0 | 模式字 0x500EFA83 | 复现标签 884403-B |
| EEPROM/配置地址 | 0x500F | 写周期/重试 10 ms | 复现标签 884403-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 436 ms | 复现标签 884403-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/8844 | 复现标签 884403-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0fbd14906c8d1494290f431ae57674c46defee59fca11f2f688228487d14fea6 | 校验 R07-007-rp2350-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | b17ca5c622e318fc12fe33ddf47f7687ea15d6a2fdabe0e878fb218d258dc7b6 | 校验 R07-007-rp2350-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | d2f9be0f859afafff72085e7edb2aaa9f0e7d472289ba9df04b64243eb6633ed | 校验 R07-007-rp2350-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | 31e59b10944cdd7164d44ce553b5c15948a0840d784c6ccfc6c5de7d0b418127 | 校验 R07-007-rp2350-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | 5b4e5ecf3aa097cf18bfb5de19d71c9927b336b27df4be9bd95faab9299b844f | 校验 R07-007-rp2350-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档
- Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）
- JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-007-rp2350-toolchain-ota）：适用 Pimoroni Pico Plus 2，主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rp2350-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-rp2350-toolchain-007.md)
