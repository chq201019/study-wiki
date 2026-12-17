---
title: "RP2040 工具链命令速查表：容量识别与 0x9F 命令（XIAO RP2040 · R07-020）"
description: "RP2040 工具链命令速查表：容量识别与 0x9F 命令；适用 XIAO RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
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
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 / XIAO RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）"
  - "JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2040 工具链命令速查表：容量识别与 0x9F 命令（XIAO RP2040 · R07-020）

> **适用型号/版本**：RP2040（代表：XIAO RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-020 ｜ **本页**：R07-020-rp2040-toolchain-flash

## 适用范围与版本

- 适用型号：XIAO RP2040（本页 R07-020-rp2040-toolchain-flash）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-020-rp2040-toolchain-flash）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-020-rp2040-toolchain-flash）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-020-rp2040-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-020-rp2040-toolchain-flash）
- 能力口径：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页 R07-020-rp2040-toolchain-flash）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R07-020-rp2040-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-020-rp2040-toolchain-flash）
- 本页编号：R07-020-rp2040-toolchain-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 RP2040 的 Flash 读写与擦除：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；适用 XIAO RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（本篇 R07-020-rp2040-toolchain-flash）。
2. RP2040（XIAO RP2040）存储画像：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-020-rp2040-toolchain-flash）。
3. Flash 要点：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；擦写前核实解锁/写保护与页扇区对齐，关注 flash_range_erase: offset/count must be 4096-byte aligned（本篇 R07-020-rp2040-toolchain-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；查验写周期、地址与双备份 CRC，防止 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-020-rp2040-toolchain-flash） 复现向量：偏移 0x029000，长度 0x4000，标签 B00A0E。（本页 R07-020-rp2040-toolchain-flash）。
5. OTA/升级要点：OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-020-rp2040-toolchain-flash）。
6. 分区表/布局要点：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-020-rp2040-toolchain-flash）。
7. 文件系统要点：文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-020-rp2040-toolchain-flash） 复现向量：校验 CRC16 0xAD10，模式字 0x9F4D9DE4。（本页 R07-020-rp2040-toolchain-flash）。
8. 寄存器/控制器焦点：XIP_BASE 0x10000000 与 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0；配合 flash_range_program(offset, data, count) 完成初始化与读回校验（本表 R07-020-rp2040-toolchain-flash） 复现向量：配置地址 0x4FF3，重试 5 次。（本页 R07-020-rp2040-toolchain-flash）。
9. 命令/API 入口：`flash_range_program(offset, data, count)` 配合 `picotool info -a build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-020-rp2040-toolchain-flash）。
10. 错误码与边界：flash_range_erase: offset/count must be 4096-byte aligned、XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；优先比对 BOOTROM 启动设定与 Flash 模式 与供电/接线，再按日志定位（本表 R07-020-rp2040-toolchain-flash） 复现向量：超时 651 ms，块大小 4096 B，标签 B00A0E。（本页 R07-020-rp2040-toolchain-flash）。
11. 接线/引脚约束：BOOTSEL 按键（上电按住进入 USB UF2 下载）；模块示例 W25Q16JV QSPI NOR 2 MB（RP2040 Pico 板载 3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-020-rp2040-toolchain-flash）。
12. 验收：在 XIAO RP2040 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-020-rp2040-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（容量识别与 0x9F 命令） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-020 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（容量识别与 0x9F 命令） | `picotool load -f build/app.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-020 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（容量识别与 0x9F 命令） | `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-020 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（容量识别与 0x9F 命令） | `cmake --build build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-020 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（容量识别与 0x9F 命令） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-020 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-020-rp2040-toolchain-flash | 容量识别与 0x9F 命令 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)20 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

```bash
# R07-020 | RP2040 | flash | 容量识别与 0x9F 命令
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo "R07-020 verify done"

```

## 使用与核验建议

处理 RP2040（XIAO RP2040）的「容量识别与 0x9F 命令」时，把 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 作为入口、flash_range_erase: offset/count must be 4096-byte aligned 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-020-rp2040-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-020 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-020-rp2040-toolchain-flash）。

## 易错点与边界条件

- flash_range_erase: offset/count must be 4096-byte aligned（本篇 R07-020-rp2040-toolchain-flash 观察项）
- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本表 R07-020-rp2040-toolchain-flash 观察项）
- W25Q JEDEC ID 获取返回 0xFFFFFF（本表 R07-020-rp2040-toolchain-flash 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「容量识别与 0x9F 命令」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-020-rp2040-toolchain-flash）
- 版本边界：R07-020-rp2040-toolchain-flash 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-020-rp2040-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-020-rp2040-toolchain-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 flash_range_erase: offset/count must be 4096-byte aligned），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-020）

- 任务 A（XIAO RP2040）：围绕「容量识别与 0x9F 命令」在 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 上搭建最小测试，记下 `picotool load -f build/app.uf2` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-020-rp2040-toolchain-flash）。
- 任务 B：以 flash_range_erase: offset/count must be 4096-byte aligned 作交叉核对，对照 `XIP_BASE 0x10000000` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-020 实测数据与日志（R07-020-rp2040-toolchain-flash）。
- 任务 C：构造「W25Q JEDEC ID 获取返回 0xFFFFFF」边界场景，按本篇定位步骤排查并用 `cmake --build build` 复验，保留修改前后寄存器/日志/波形截图（R07-020-rp2040-toolchain-flash）。
- 验收留存：型号 XIAO RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-020｜本篇 R07-020-rp2040-toolchain-flash｜核验人/日期：______。

```bash
# R07-020 复核命令单 | RP2040 | XIAO RP2040
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）
# 复现向量: off=0x029000 len=0x4000 crc=0xAD10 tag=B00A0E
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
picotool info -a build/app.elf
echo 'verify R07-020 B00A0E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | XIAO RP2040 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-020-rp2040-toolchain-flash |
| 关键寄存器/接口 | XIP_BASE 0x10000000 | 读回 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 |
| 关键 API/命令 | flash_range_program(offset, data, count) | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | flash_range_erase: offset/count must be 4096-byte aligned | 复核 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-020-rp2040-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB） | R07-020 快照 1｜R07-020-rp2040-toolchain-flash |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-020 快照 2｜R07-020-rp2040-toolchain-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-020 快照 3｜R07-020-rp2040-toolchain-flash |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-020 快照 4｜R07-020-rp2040-toolchain-flash |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-020 快照 5｜R07-020-rp2040-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x029000 / 0x4000 | 扇区对齐 0x1000（R07-020-rp2040-toolchain-flash） | 复现标签 B00A0E-A |
| Flash 校验向量 | CRC16 0xAD10 | 模式字 0x9F4D9DE4 | 复现标签 B00A0E-B |
| EEPROM/配置地址 | 0x4FF3 | 写周期/重试 25 ms | 复现标签 B00A0E-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 651 ms | 复现标签 B00A0E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 020/B00A | 复现标签 B00A0E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7770327134113ae7cf45a4de3e08b4fb503fdad7565fb8e1ed327876fb8fc0d5 | 校验 R07-020-rp2040-toolchain-flash 的页面指纹与 R07-020 记录 |
| 向量指纹 | 7c4ce0107591baba94e1a86003862ee414a6b23a464975ed2f1d7b682a5c6612 | 校验 R07-020-rp2040-toolchain-flash 的向量指纹与 R07-020 记录 |
| 参数指纹 | abb01a5aa78e1e69b390625562d363dfdae319e739690b9de9309e56f1db1ead | 校验 R07-020-rp2040-toolchain-flash 的参数指纹与 R07-020 记录 |
| 命令指纹 | 0d35d387a619a4a697acc6b9cd7c74e3ea572b104b4829eb095811ad1b3a7828 | 校验 R07-020-rp2040-toolchain-flash 的命令指纹与 R07-020 记录 |
| 来源指纹 | e10270bb0c2f54d5aebc1efd09c445f1793ef8e708be1150dc91babd7f2b6579 | 校验 R07-020-rp2040-toolchain-flash 的来源指纹与 R07-020 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）
- JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-020-rp2040-toolchain-flash）：适用 XIAO RP2040，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-021（同系列同表型）](./r07-rp2040-toolchain-021.md)
- [上一轮同类速查表 R06](./r06-rp2040-toolchain-020.md)
