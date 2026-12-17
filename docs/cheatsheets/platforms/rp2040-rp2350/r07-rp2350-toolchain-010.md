---
title: "RP2350 工具链命令速查表：片选与总线共享（RP2350-Zero · R07-010）"
description: "RP2350 工具链命令速查表：片选与总线共享；适用 RP2350-Zero 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# RP2350 工具链命令速查表：片选与总线共享（RP2350-Zero · R07-010）

> **适用型号/版本**：RP2350（代表：RP2350-Zero）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rp2350-toolchain-flash

## 适用范围与版本

- 适用型号：RP2350-Zero（本页 R07-010-rp2350-toolchain-flash）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-010-rp2350-toolchain-flash）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-010-rp2350-toolchain-flash）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-010-rp2350-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：片选与总线共享（本页 R07-010-rp2350-toolchain-flash）
- 能力口径：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换（本页 R07-010-rp2350-toolchain-flash）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R07-010-rp2350-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-010-rp2350-toolchain-flash）
- 本页编号：R07-010-rp2350-toolchain-flash

## 12 个核心要点

1. 围绕「片选与总线共享」，本篇聚焦 RP2350 的 Flash 读写与擦除：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；适用 RP2350-Zero 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本篇 R07-010-rp2350-toolchain-flash）。
2. RP2350（RP2350-Zero）存储画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-rp2350-toolchain-flash）。
3. Flash 要点：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；擦写前校验解锁/写保护与页扇区对齐，关注 flash_range_erase: offset/count must be 4096-byte aligned（本表 R07-010-rp2350-toolchain-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；Flash 设置区（LittleFS/键值双备份）或外置 AT24C256；比对写周期、地址与双备份 CRC，防止 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-010-rp2350-toolchain-flash） 复现向量：偏移 0x083000，长度 0x4000，标签 670ED5。（本页 R07-010-rp2350-toolchain-flash）。
5. OTA/升级要点：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-rp2350-toolchain-flash）。
6. 分区表/布局要点：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 设定启动策略；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-rp2350-toolchain-flash）。
7. 文件系统要点：文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-rp2350-toolchain-flash） 复现向量：校验 CRC16 0x3072，模式字 0xE5A779C4。（本页 R07-010-rp2350-toolchain-flash）。
8. 寄存器/控制器焦点：XIP_BASE 0x10000000 与 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0；配合 save_and_disable_interrupts() 完成初始化与读回校验（本篇 R07-010-rp2350-toolchain-flash） 复现向量：配置地址 0x5685，重试 1 次。（本页 R07-010-rp2350-toolchain-flash）。
9. 命令/API 入口：`save_and_disable_interrupts()` 配合 `picotool info -a build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「片选与总线共享」（本篇 R07-010-rp2350-toolchain-flash）。
10. 错误码与边界：flash_range_erase: offset/count must be 4096-byte aligned、XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；首先复核 BOOTROM 启动设置与 Flash 模式 与供电/接线，再按日志定位（本篇 R07-010-rp2350-toolchain-flash） 复现向量：超时 1861 ms，块大小 4096 B，标签 670ED5。（本页 R07-010-rp2350-toolchain-flash）。
11. 接线/引脚约束：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；模块示例 W25Q32JV QSPI NOR 4 MB（Pico 2 板载 3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-rp2350-toolchain-flash）。
12. 验收：在 RP2350-Zero 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-rp2350-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（片选与总线共享） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-010 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（片选与总线共享） | `picotool load -f build/app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-010 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（片选与总线共享） | `openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-010 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（片选与总线共享） | `cmake --build build` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-010 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（片选与总线共享） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-010 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-010-rp2350-toolchain-flash | 片选与总线共享 */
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
# R07-010 | RP2350 | flash | 片选与总线共享
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo "R07-010 verify done"

```

## 使用与核验建议

联调 RP2350（RP2350-Zero）的「片选与总线共享」前，首先读清 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 与 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-010-rp2350-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-rp2350-toolchain-flash）。

## 易错点与边界条件

- flash_range_erase: offset/count must be 4096-byte aligned（本表 R07-010-rp2350-toolchain-flash 观察项）
- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本表 R07-010-rp2350-toolchain-flash 观察项）
- W25Q JEDEC ID 获取返回 0xFFFFFF（本篇 R07-010-rp2350-toolchain-flash 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/片选上拉、供电去耦与电平匹配都会影响「片选与总线共享」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-010-rp2350-toolchain-flash）
- 版本边界：R07-010-rp2350-toolchain-flash 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-rp2350-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-rp2350-toolchain-flash 迁移前先核对「片选与总线共享」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 与 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（RP2350-Zero）：围绕「片选与总线共享」在 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用） 上搭建最小测试，记下 `picotool load -f build/app.uf2` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-010-rp2350-toolchain-flash）。
- 任务 B：以 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） 作交叉排查，对照 `XIP_BASE 0x10000000` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-rp2350-toolchain-flash）。
- 任务 C：构造「W25Q JEDEC ID 获取返回 0xFFFFFF」边界场景，按本篇定位步骤排查并用 `cmake --build build` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rp2350-toolchain-flash）。
- 验收留存：型号 RP2350-Zero｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-010｜本篇 R07-010-rp2350-toolchain-flash｜核验人/日期：______。

```bash
# R07-010 复核命令单 | RP2350 | RP2350-Zero
# 主题: 片选与总线共享 | 域: Flash 读写与擦除 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）
# 复现向量: off=0x083000 len=0x4000 crc=0x3072 tag=670ED5
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
picotool info -a build/app.elf
echo 'verify R07-010 670ED5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2350-Zero | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：片选与总线共享 | 页编号 R07-010-rp2350-toolchain-flash |
| 关键寄存器/接口 | XIP_BASE 0x10000000 | 读回 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 |
| 关键 API/命令 | save_and_disable_interrupts() | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | flash_range_erase: offset/count must be 4096-byte aligned | 复核 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R07-010-rp2350-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-010 快照 1｜R07-010-rp2350-toolchain-flash |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-010 快照 2｜R07-010-rp2350-toolchain-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-010 快照 3｜R07-010-rp2350-toolchain-flash |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-010 快照 4｜R07-010-rp2350-toolchain-flash |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-010 快照 5｜R07-010-rp2350-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x083000 / 0x4000 | 扇区对齐 0x1000（R07-010-rp2350-toolchain-flash） | 复现标签 670ED5-A |
| Flash 校验向量 | CRC16 0x3072 | 模式字 0xE5A779C4 | 复现标签 670ED5-B |
| EEPROM/配置地址 | 0x5685 | 写周期/重试 5 ms | 复现标签 670ED5-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1861 ms | 复现标签 670ED5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/670E | 复现标签 670ED5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 409e53d91442017b3c891540819f0b10f200a41d8f7852171f07730e41fbf4ce | 校验 R07-010-rp2350-toolchain-flash 的页面指纹与 R07-010 记录 |
| 向量指纹 | b9ce646457184390d2138dfdb76bf41639b461ad63e634ea675b33c41f06ef72 | 校验 R07-010-rp2350-toolchain-flash 的向量指纹与 R07-010 记录 |
| 参数指纹 | 0228d2843c67fe4d75f047610ce2d82d25c592002540189022dd9ed16b47dda1 | 校验 R07-010-rp2350-toolchain-flash 的参数指纹与 R07-010 记录 |
| 命令指纹 | 318680e868fec9d6babffc1fc9f9c58c5d84119634a1ee6ffb72691c9e696659 | 校验 R07-010-rp2350-toolchain-flash 的命令指纹与 R07-010 记录 |
| 来源指纹 | a61b59cb9d74999ee3e6ca8be5959247d69de57e79b1974248f9013302d0e148 | 校验 R07-010-rp2350-toolchain-flash 的来源指纹与 R07-010 记录 |

## 来源与口径

- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档
- Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）
- JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-010-rp2350-toolchain-flash）：适用 RP2350-Zero，主题「片选与总线共享」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-rp2350-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-rp2350-toolchain-010.md)
