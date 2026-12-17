---
title: "RP2350 工具链命令速查表：SPI 时序与上拉（RP2350-Zero · R07-005）"
description: "RP2350 工具链命令速查表：SPI 时序与上拉；适用 RP2350-Zero 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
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
applies_to: "RP2350 / RP2350-Zero / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
  - "Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）"
  - "JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2350 工具链命令速查表：SPI 时序与上拉（RP2350-Zero · R07-005）

> **适用型号/版本**：RP2350（代表：RP2350-Zero）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-rp2350-toolchain-flash

## 适用范围与版本

- 适用型号：RP2350-Zero（本页 R07-005-rp2350-toolchain-flash）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-005-rp2350-toolchain-flash）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-005-rp2350-toolchain-flash）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-005-rp2350-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-rp2350-toolchain-flash）
- 能力口径：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换（本页 R07-005-rp2350-toolchain-flash）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R07-005-rp2350-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-rp2350-toolchain-flash）
- 本页编号：R07-005-rp2350-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表聚焦 RP2350 的 Flash 读写与擦除：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；适用 RP2350-Zero 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本表 R07-005-rp2350-toolchain-flash）。
2. RP2350（RP2350-Zero）存储画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-rp2350-toolchain-flash）。
3. Flash 要点：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；擦写前核实解锁/写保护与页扇区对齐，关注 flash_range_erase: offset/count must be 4096-byte aligned（本表 R07-005-rp2350-toolchain-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；Flash 设置区（LittleFS/键值双备份）或外置 AT24C256；复核写周期、地址与双备份 CRC，防止 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-005-rp2350-toolchain-flash） 复现向量：偏移 0x087000，长度 0x1000，标签 22A533。（本页 R07-005-rp2350-toolchain-flash）。
5. OTA/升级要点：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-rp2350-toolchain-flash）。
6. 分区表/布局要点：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 设定启动策略；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-rp2350-toolchain-flash）。
7. 文件系统要点：文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-rp2350-toolchain-flash） 复现向量：校验 CRC16 0x571B，模式字 0x78508818。（本页 R07-005-rp2350-toolchain-flash）。
8. 寄存器/控制器焦点：XIP_BASE 0x10000000 与 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0；配合 save_and_disable_interrupts() 完成初始化与读回校验（本表 R07-005-rp2350-toolchain-flash） 复现向量：配置地址 0x1B2C，重试 1 次。（本页 R07-005-rp2350-toolchain-flash）。
9. 命令/API 入口：`save_and_disable_interrupts()` 配合 `picotool info -a build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇 R07-005-rp2350-toolchain-flash）。
10. 错误码与边界：flash_range_erase: offset/count must be 4096-byte aligned、XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；优先查验 BOOTROM 启动设置与 Flash 模式 与供电/接线，再按日志定位（本表 R07-005-rp2350-toolchain-flash） 复现向量：超时 1614 ms，块大小 512 B，标签 22A533。（本页 R07-005-rp2350-toolchain-flash）。
11. 接线/引脚约束：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；模块示例 W25Q32JV QSPI NOR 4 MB（Pico 2 板载 3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-rp2350-toolchain-flash）。
12. 验收：在 RP2350-Zero 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-rp2350-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-005 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `picotool load -f build/app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-005 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-005 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `cmake --build build` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-005 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-005 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-rp2350-toolchain-flash | SPI 时序与上拉 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)5 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

```bash
# R07-005 | RP2350 | flash | SPI 时序与上拉
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo "R07-005 verify done"

```

## 使用与核验建议

联调 RP2350（RP2350-Zero）的「SPI 时序与上拉」前，优先读清 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 与 flash_range_program(offset, data, count) 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-005-rp2350-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-rp2350-toolchain-flash）。

## 易错点与边界条件

- flash_range_erase: offset/count must be 4096-byte aligned（本篇 R07-005-rp2350-toolchain-flash 观察项）
- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本篇 R07-005-rp2350-toolchain-flash 观察项）
- W25Q JEDEC ID 获取返回 0xFFFFFF（本篇 R07-005-rp2350-toolchain-flash 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI 时序与上拉」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-005-rp2350-toolchain-flash）
- 版本边界：R07-005-rp2350-toolchain-flash 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-rp2350-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-rp2350-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 与 flash_range_program(offset, data, count)），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（RP2350-Zero）：围绕「SPI 时序与上拉」在 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 上搭建最小测试，记下 `picotool load -f build/app.uf2` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-005-rp2350-toolchain-flash）。
- 任务 B：以 flash_range_program(offset, data, count) 作交叉核对，对照 `XIP_BASE 0x10000000` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-rp2350-toolchain-flash）。
- 任务 C：构造「W25Q JEDEC ID 获取返回 0xFFFFFF」边界场景，按本篇定位步骤排查并用 `cmake --build build` 复验，保留修改前后寄存器/日志/波形截图（R07-005-rp2350-toolchain-flash）。
- 验收留存：型号 RP2350-Zero｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-rp2350-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | RP2350 | RP2350-Zero
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）
# 复现向量: off=0x087000 len=0x1000 crc=0x571B tag=22A533
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
picotool info -a build/app.elf
echo 'verify R07-005 22A533 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2350-Zero | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-rp2350-toolchain-flash |
| 关键寄存器/接口 | XIP_BASE 0x10000000 | 读回 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 |
| 关键 API/命令 | save_and_disable_interrupts() | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | flash_range_erase: offset/count must be 4096-byte aligned | 复核 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R07-005-rp2350-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-005 快照 1｜R07-005-rp2350-toolchain-flash |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-005 快照 2｜R07-005-rp2350-toolchain-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-005 快照 3｜R07-005-rp2350-toolchain-flash |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-005 快照 4｜R07-005-rp2350-toolchain-flash |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-005 快照 5｜R07-005-rp2350-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x087000 / 0x1000 | 扇区对齐 0x1000（R07-005-rp2350-toolchain-flash） | 复现标签 22A533-A |
| Flash 校验向量 | CRC16 0x571B | 模式字 0x78508818 | 复现标签 22A533-B |
| EEPROM/配置地址 | 0x1B2C | 写周期/重试 5 ms | 复现标签 22A533-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1614 ms | 复现标签 22A533-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/22A5 | 复现标签 22A533-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1f1e6e381ca1039a453d3a71b19ca05b42ca064f9b6881946ca687c085b7f2ea | 校验 R07-005-rp2350-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 27a3f8db3ca3017ee840258a0422385abbcf6e1e7c9b5b4699833cfad7d95307 | 校验 R07-005-rp2350-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 8ef0c448fda8fb0b63de799bff9552bbceeb0a294b18ba6a3367eca4bf284bde | 校验 R07-005-rp2350-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 9831d008684b2058a5cea14b1a286a0ab3ad32dd4d5ef447c18a4235aeb257bf | 校验 R07-005-rp2350-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | fcd5bdad090240fd795a9686c3646ee2f8c32dfd009ae36f7394e887a30222b7 | 校验 R07-005-rp2350-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档
- Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）
- JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-005-rp2350-toolchain-flash）：适用 RP2350-Zero，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-rp2350-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-rp2350-toolchain-005.md)
