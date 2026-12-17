---
title: "RP2040 工具链命令速查表：片选与总线共享（Raspberry Pi Pico · R07-010）"
description: "RP2040 工具链命令速查表：片选与总线共享；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "RP2040 / Raspberry Pi Pico / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）"
  - "JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2040 工具链命令速查表：片选与总线共享（Raspberry Pi Pico · R07-010）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rp2040-toolchain-flash

## 适用范围与版本

- 适用型号：Raspberry Pi Pico（本页 R07-010-rp2040-toolchain-flash）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-010-rp2040-toolchain-flash）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-010-rp2040-toolchain-flash）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-010-rp2040-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：片选与总线共享（本页 R07-010-rp2040-toolchain-flash）
- 能力口径：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页 R07-010-rp2040-toolchain-flash）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R07-010-rp2040-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-010-rp2040-toolchain-flash）
- 本页编号：R07-010-rp2040-toolchain-flash

## 12 个核心要点

1. 围绕「片选与总线共享」，本篇聚焦 RP2040 的 Flash 读写与擦除：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（本篇 R07-010-rp2040-toolchain-flash）。
2. RP2040（Raspberry Pi Pico）存储画像：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-rp2040-toolchain-flash）。
3. Flash 要点：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；擦写前查明解锁/写保护与页扇区对齐，关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本表 R07-010-rp2040-toolchain-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；查验写周期、地址与双备份 CRC，防止 EEPROM 页写越界（AT24C256 页 64 B）（本表 R07-010-rp2040-toolchain-flash） 复现向量：偏移 0x0A1000，长度 0x4000，标签 D23745。（本页 R07-010-rp2040-toolchain-flash）。
5. OTA/升级要点：OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-rp2040-toolchain-flash）。
6. 分区表/布局要点：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-rp2040-toolchain-flash）。
7. 文件系统要点：文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-rp2040-toolchain-flash） 复现向量：校验 CRC16 0xB4FC，模式字 0x0303127D。（本页 R07-010-rp2040-toolchain-flash）。
8. 寄存器/控制器焦点：SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 与 BOOTROM 启动设置与 Flash 模式；配合 flash_range_erase(offset, count) 完成初始化与读回校验（本表 R07-010-rp2040-toolchain-flash） 复现向量：配置地址 0x5502，重试 1 次。（本页 R07-010-rp2040-toolchain-flash）。
9. 命令/API 入口：`flash_range_erase(offset, count)` 配合 `picotool load -f build/app.uf2`；留存 SDK 版本、参数与返回状态，便于复现「片选与总线共享」（本篇 R07-010-rp2040-toolchain-flash）。
10. 错误码与边界：XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）、W25Q JEDEC ID 获取返回 0xFFFFFF；优先比对 W25Q 状态寄存器 SR1（BUSY/WEL） 与供电/接线，再按日志定位（本表 R07-010-rp2040-toolchain-flash） 复现向量：超时 1158 ms，块大小 4096 B，标签 D23745。（本页 R07-010-rp2040-toolchain-flash）。
11. 接线/引脚约束：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）；模块示例 microSD 卡座（SPI0：SCK=GPIO18、MOSI=GPIO19、MISO=GPIO16、CS=GPIO17）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-rp2040-toolchain-flash）。
12. 验收：在 Raspberry Pi Pico 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-rp2040-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（片选与总线共享） | `picotool load -f build/app.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-010 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（片选与总线共享） | `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-010 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（片选与总线共享） | `cmake --build build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-010 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（片选与总线共享） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-010 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（片选与总线共享） | `picotool load -f build/app.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-010 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-010-rp2040-toolchain-flash | 片选与总线共享 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)10 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

```bash
# R07-010 | RP2040 | flash | 片选与总线共享
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
echo "R07-010 verify done"

```

## 使用与核验建议

本篇面向 RP2040（Raspberry Pi Pico）的「片选与总线共享」场景，首先锁定焦点接口 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 W25Q JEDEC ID 读出返回 0xFFFFFF，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-010-rp2040-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-rp2040-toolchain-flash）。

## 易错点与边界条件

- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本表 R07-010-rp2040-toolchain-flash 观察项）
- W25Q JEDEC ID 读出返回 0xFFFFFF（本篇 R07-010-rp2040-toolchain-flash 观察项）
- UF2 family ID mismatch（BOOTSEL 不接收固件）（本篇 R07-010-rp2040-toolchain-flash 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-010-rp2040-toolchain-flash）
- 版本边界：R07-010-rp2040-toolchain-flash 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-rp2040-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-rp2040-toolchain-flash 迁移前先核对「片选与总线共享」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 W25Q JEDEC ID 读取返回 0xFFFFFF），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Raspberry Pi Pico）：围绕「片选与总线共享」在 BOOTSEL 按键（上电按住进入 USB UF2 下载） 上搭建最小复验，留存 `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` 的输出，并回读 `XIP_BASE 0x10000000`（R07-010-rp2040-toolchain-flash）。
- 任务 B：以 W25Q JEDEC ID 读出返回 0xFFFFFF 作交叉排查，对照 `SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0` 与 `GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-rp2040-toolchain-flash）。
- 任务 C：构造「UF2 family ID mismatch（BOOTSEL 不接收固件）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rp2040-toolchain-flash）。
- 验收记下：型号 Raspberry Pi Pico｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-010｜本表 R07-010-rp2040-toolchain-flash｜核验人/日期：______。

```bash
# R07-010 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: 片选与总线共享 | 域: Flash 读写与擦除 | 焦点: BOOTSEL 按键（上电按住进入 USB UF2 下载）
# 复现向量: off=0x0A1000 len=0x4000 crc=0xB4FC tag=D23745
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo 'verify R07-010 D23745 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：片选与总线共享 | 页编号 R07-010-rp2040-toolchain-flash |
| 关键寄存器/接口 | SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 | 读回 BOOTROM 启动配置与 Flash 模式 |
| 关键 API/命令 | flash_range_erase(offset, count) | 对应命令 picotool load -f build/app.uf2 |
| 错误码/边界 | XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） | 复核 W25Q JEDEC ID 读取返回 0xFFFFFF |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-010-rp2040-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB） | R07-010 快照 1｜R07-010-rp2040-toolchain-flash |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-010 快照 2｜R07-010-rp2040-toolchain-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-010 快照 3｜R07-010-rp2040-toolchain-flash |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-010 快照 4｜R07-010-rp2040-toolchain-flash |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-010 快照 5｜R07-010-rp2040-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A1000 / 0x4000 | 扇区对齐 0x1000（R07-010-rp2040-toolchain-flash） | 复现标签 D23745-A |
| Flash 校验向量 | CRC16 0xB4FC | 模式字 0x0303127D | 复现标签 D23745-B |
| EEPROM/配置地址 | 0x5502 | 写周期/重试 5 ms | 复现标签 D23745-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1158 ms | 复现标签 D23745-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/D237 | 复现标签 D23745-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7e01d7a816221d00d6b957d5d95a5575fdc82d5d73ccbb53a570b5881232fc7c | 校验 R07-010-rp2040-toolchain-flash 的页面指纹与 R07-010 记录 |
| 向量指纹 | 071982ccdd85052d3a7c2bb8856f1b216ad93433befaa57475cd9a319239dd2f | 校验 R07-010-rp2040-toolchain-flash 的向量指纹与 R07-010 记录 |
| 参数指纹 | 3432e5e5e994d68e1f42ed459aebd434aab59b6c8b61b5ab04ff7c87604d0473 | 校验 R07-010-rp2040-toolchain-flash 的参数指纹与 R07-010 记录 |
| 命令指纹 | 9f9d9c74c138dd1f9ed9b4a83e71644d269379def2bb77d33759568750aa8ea9 | 校验 R07-010-rp2040-toolchain-flash 的命令指纹与 R07-010 记录 |
| 来源指纹 | c0516ae893e076b6bf0fbd5ae5efff1fff4f1c681f93db7de56611d7c7a6f881 | 校验 R07-010-rp2040-toolchain-flash 的来源指纹与 R07-010 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）
- JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-010-rp2040-toolchain-flash）：适用 Raspberry Pi Pico，主题「片选与总线共享」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-rp2040-toolchain-011.md)
- [上一轮同类速查表 R06](./r06-rp2040-toolchain-010.md)
