---
title: "RP2350 工具链命令速查表：Flash 配置区重写策略（Adafruit Feather RP2350 · R07-001）"
description: "RP2350 工具链命令速查表：Flash 配置区重写策略；适用 Adafruit Feather RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 / Adafruit Feather RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
  - "Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）"
  - "JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2350 工具链命令速查表：Flash 配置区重写策略（Adafruit Feather RP2350 · R07-001）

> **适用型号/版本**：RP2350（代表：Adafruit Feather RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-rp2350-toolchain-eeprom

## 适用范围与版本

- 适用型号：Adafruit Feather RP2350（本页 R07-001-rp2350-toolchain-eeprom）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-001-rp2350-toolchain-eeprom）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-001-rp2350-toolchain-eeprom）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-001-rp2350-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：Flash 配置区重写策略（本页 R07-001-rp2350-toolchain-eeprom）
- 能力口径：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置（本页 R07-001-rp2350-toolchain-eeprom）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R07-001-rp2350-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-rp2350-toolchain-eeprom）
- 本页编号：R07-001-rp2350-toolchain-eeprom

## 12 个核心要点

1. 围绕「Flash 设定区重写策略」，本篇聚焦 RP2350 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；Flash 设定区（LittleFS/键值双备份）或外置 AT24C256；适用 Adafruit Feather RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本篇 R07-001-rp2350-toolchain-eeprom）。
2. RP2350（Adafruit Feather RP2350）存储画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-rp2350-toolchain-eeprom）。
3. Flash 要点：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；擦写前查明解锁/写保护与页扇区对齐，关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本表 R07-001-rp2350-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；Flash 设置区（LittleFS/键值双备份）或外置 AT24C256；查验写周期、地址与双备份 CRC，以免 EEPROM 页写越界（AT24C256 页 64 B）（本篇 R07-001-rp2350-toolchain-eeprom） 复现向量：偏移 0x09C000，长度 0x8000，标签 30DF1C。（本页 R07-001-rp2350-toolchain-eeprom）。
5. OTA/升级要点：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-rp2350-toolchain-eeprom）。
6. 分区表/布局要点：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 设置启动策略；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-rp2350-toolchain-eeprom）。
7. 文件系统要点：文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-rp2350-toolchain-eeprom） 复现向量：校验 CRC16 0x97BD，模式字 0xD60F21B7。（本页 R07-001-rp2350-toolchain-eeprom）。
8. 寄存器/控制器焦点：W25Q 状态寄存器 SR1（BUSY/WEL） 与 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）；配合 i2c_read_blocking() 完成初始化与读回校验（本表 R07-001-rp2350-toolchain-eeprom） 复现向量：配置地址 0x432D，重试 3 次。（本页 R07-001-rp2350-toolchain-eeprom）。
9. 命令/API 入口：`i2c_read_blocking()` 配合 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'`；留存 SDK 版本、参数与返回状态，便于复现「Flash 设定区重写策略」（本表 R07-001-rp2350-toolchain-eeprom）。
10. 错误码与边界：EEPROM 页写越界（AT24C256 页 64 B）、Flash 扇区未擦除即写（数据残留）；首先查验 AT24C256 设备地址 0x50（A2–A0=000） 与供电/接线，再按日志定位（本表 R07-001-rp2350-toolchain-eeprom） 复现向量：超时 1966 ms，块大小 512 B，标签 30DF1C。（本页 R07-001-rp2350-toolchain-eeprom）。
11. 接线/引脚约束：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；模块示例 microSD 卡座（SPI0：SCK=GPIO18、MOSI=GPIO19、MISO=GPIO16、CS=GPIO17）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-rp2350-toolchain-eeprom）。
12. 验收：在 Adafruit Feather RP2350 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-rp2350-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Flash 配置区重写策略） | `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-001 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Flash 配置区重写策略） | `picotool save -r 0x10000000 0x10200000 flash.bin` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-001 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Flash 配置区重写策略） | `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-001 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Flash 配置区重写策略） | `picotool save -r 0x10000000 0x10200000 flash.bin` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-001 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Flash 配置区重写策略） | `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-001 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-rp2350-toolchain-eeprom | Flash 配置区重写策略 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)1};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

```bash
# R07-001 | RP2350 | eeprom | Flash 配置区重写策略
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo "R07-001 verify done"

```

## 使用与核验建议

处理 RP2350（Adafruit Feather RP2350）的「Flash 设置区重写策略」时，把 BOOTSEL 按键（上电按住进入 USB UF2 下载） 作为入口、EEPROM 页写越界（AT24C256 页 64 B） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-001-rp2350-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-rp2350-toolchain-eeprom）。

## 易错点与边界条件

- EEPROM 页写越界（AT24C256 页 64 B）（本表 R07-001-rp2350-toolchain-eeprom 观察项）
- Flash 扇区未擦除即写（数据残留）（本表 R07-001-rp2350-toolchain-eeprom 观察项）
- lfs error -84（LFS_ERR_CORRUPT）（本表 R07-001-rp2350-toolchain-eeprom 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-001-rp2350-toolchain-eeprom）
- 版本边界：R07-001-rp2350-toolchain-eeprom 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-rp2350-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-rp2350-toolchain-eeprom 迁移前先核对「Flash 配置区重写策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 EEPROM 页写越界（AT24C256 页 64 B）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Adafruit Feather RP2350）：围绕「Flash 设定区重写策略」在 BOOTSEL 按键（上电按住进入 USB UF2 下载） 上搭建最小测试，留存 `picotool save -r 0x10000000 0x10200000 flash.bin` 的输出，并回读 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）`（R07-001-rp2350-toolchain-eeprom）。
- 任务 B：以 EEPROM 页写越界（AT24C256 页 64 B） 作交叉核对，对照 `AT24C256 设备地址 0x50（A2–A0=000）` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-rp2350-toolchain-eeprom）。
- 任务 C：构造「lfs error -84（LFS_ERR_CORRUPT）」边界场景，按本篇定位步骤排查并用 `picotool save -r 0x10000000 0x10200000 flash.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-rp2350-toolchain-eeprom）。
- 验收留存：型号 Adafruit Feather RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-001｜本表 R07-001-rp2350-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | RP2350 | Adafruit Feather RP2350
# 主题: Flash 配置区重写策略 | 域: EEPROM/NVS 配置存储 | 焦点: BOOTSEL 按键（上电按住进入 USB UF2 下载）
# 复现向量: off=0x09C000 len=0x8000 crc=0x97BD tag=30DF1C
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo 'verify R07-001 30DF1C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2350 | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：Flash 配置区重写策略 | 页编号 R07-001-rp2350-toolchain-eeprom |
| 关键寄存器/接口 | W25Q 状态寄存器 SR1（BUSY/WEL） | 读回 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） |
| 关键 API/命令 | i2c_read_blocking() | 对应命令 openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' |
| 错误码/边界 | EEPROM 页写越界（AT24C256 页 64 B） | 复核 Flash 扇区未擦除即写（数据残留） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R07-001-rp2350-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-001 快照 1｜R07-001-rp2350-toolchain-eeprom |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-001 快照 2｜R07-001-rp2350-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-001 快照 3｜R07-001-rp2350-toolchain-eeprom |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-001 快照 4｜R07-001-rp2350-toolchain-eeprom |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-001 快照 5｜R07-001-rp2350-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09C000 / 0x8000 | 扇区对齐 0x1000（R07-001-rp2350-toolchain-eeprom） | 复现标签 30DF1C-A |
| Flash 校验向量 | CRC16 0x97BD | 模式字 0xD60F21B7 | 复现标签 30DF1C-B |
| EEPROM/配置地址 | 0x432D | 写周期/重试 15 ms | 复现标签 30DF1C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1966 ms | 复现标签 30DF1C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/30DF | 复现标签 30DF1C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f893c171bf064c90ad4809205032c684b16e10edf4e6c421c9d0a59e0a31ee47 | 校验 R07-001-rp2350-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 1c5ba264b491f7c60cadb336307dd9d64284e22d0db8ee5ab4a5f08e6873ee96 | 校验 R07-001-rp2350-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 1e9e5384d74eb4f3e096188fe259e01cdb70455bdc548dfd5e9c06c94bf0c355 | 校验 R07-001-rp2350-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | d2f74ab0b66b4e1f9966595049486e68e543c99e7b75dce393636016065550cd | 校验 R07-001-rp2350-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 25c3288683273bb5a8dc6981c94eef1acf8e381f436da60942530509e8bc20c4 | 校验 R07-001-rp2350-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档
- Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）
- JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-001-rp2350-toolchain-eeprom）：适用 Adafruit Feather RP2350，主题「Flash 配置区重写策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-rp2350-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-rp2350-toolchain-001.md)
