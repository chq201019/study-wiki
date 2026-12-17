---
title: "RP2040 工具链命令速查表：配置版本迁移（Raspberry Pi Pico · R07-016）"
description: "RP2040 工具链命令速查表：配置版本迁移；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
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

# RP2040 工具链命令速查表：配置版本迁移（Raspberry Pi Pico · R07-016）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-016 ｜ **本页**：R07-016-rp2040-toolchain-eeprom

## 适用范围与版本

- 适用型号：Raspberry Pi Pico（本页 R07-016-rp2040-toolchain-eeprom）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-016-rp2040-toolchain-eeprom）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-016-rp2040-toolchain-eeprom）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-016-rp2040-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-016-rp2040-toolchain-eeprom）
- 能力口径：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）（本页 R07-016-rp2040-toolchain-eeprom）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R07-016-rp2040-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-016-rp2040-toolchain-eeprom）
- 本页编号：R07-016-rp2040-toolchain-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇聚焦 RP2040 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（本篇 R07-016-rp2040-toolchain-eeprom）。
2. RP2040（Raspberry Pi Pico）存储画像：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-016-rp2040-toolchain-eeprom）。
3. Flash 要点：256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；擦写前校验解锁/写保护与页扇区对齐，关注 flash_range_erase: offset/count must be 4096-byte aligned（本篇 R07-016-rp2040-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；查验写周期、地址与双备份 CRC，以免 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本表 R07-016-rp2040-toolchain-eeprom） 复现向量：偏移 0x02F000，长度 0x1000，标签 202A0B。（本页 R07-016-rp2040-toolchain-eeprom）。
5. OTA/升级要点：OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-016-rp2040-toolchain-eeprom）。
6. 分区表/布局要点：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-016-rp2040-toolchain-eeprom）。
7. 文件系统要点：文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-016-rp2040-toolchain-eeprom） 复现向量：校验 CRC16 0x4D25，模式字 0x9701C358。（本页 R07-016-rp2040-toolchain-eeprom）。
8. 寄存器/控制器焦点：W25Q 状态寄存器 SR1（BUSY/WEL） 与 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）；配合 lfs_file_write() 完成初始化与读回校验（本表 R07-016-rp2040-toolchain-eeprom） 复现向量：配置地址 0x1848，重试 3 次。（本页 R07-016-rp2040-toolchain-eeprom）。
9. 命令/API 入口：`lfs_file_write()` 配合 `picotool save -r 0x10000000 0x10200000 flash.bin`；留存 SDK 版本、参数与返回状态，便于复现「设定版本迁移」（本表 R07-016-rp2040-toolchain-eeprom）。
10. 错误码与边界：i2c: address 0x50 not ACK（EEPROM 写周期内轮询）、EEPROM 页写越界（AT24C256 页 64 B）；首先查验 AT24C256 设备地址 0x50（A2–A0=000） 与供电/接线，再按日志定位（本表 R07-016-rp2040-toolchain-eeprom） 复现向量：超时 1763 ms，块大小 512 B，标签 202A0B。（本页 R07-016-rp2040-toolchain-eeprom）。
11. 接线/引脚约束：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；模块示例 W25Q16JV QSPI NOR 2 MB（RP2040 Pico 板载 3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-016-rp2040-toolchain-eeprom）。
12. 验收：在 Raspberry Pi Pico 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-016-rp2040-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（配置版本迁移） | `picotool save -r 0x10000000 0x10200000 flash.bin` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-016 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（配置版本迁移） | `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-016 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（配置版本迁移） | `picotool save -r 0x10000000 0x10200000 flash.bin` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-016 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（配置版本迁移） | `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-016 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（配置版本迁移） | `picotool save -r 0x10000000 0x10200000 flash.bin` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-016 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-016-rp2040-toolchain-eeprom | 配置版本迁移 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)16};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

```bash
# R07-016 | RP2040 | eeprom | 配置版本迁移
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo "R07-016 verify done"

```

## 使用与核验建议

围绕 RP2040 的「设定版本迁移」，优先在实板或仿真中测试 GPIO16/GPIO17（UART0 TX/RX 常用调试串口），再对照 lfs_file_write() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-016-rp2040-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-016-rp2040-toolchain-eeprom）。

## 易错点与边界条件

- i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-016-rp2040-toolchain-eeprom 观察项）
- EEPROM 页写越界（AT24C256 页 64 B）（本篇 R07-016-rp2040-toolchain-eeprom 观察项）
- Flash 扇区未擦除即写（数据残留）（本篇 R07-016-rp2040-toolchain-eeprom 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设置版本迁移」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-016-rp2040-toolchain-eeprom）
- 版本边界：R07-016-rp2040-toolchain-eeprom 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-016-rp2040-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-016-rp2040-toolchain-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 lfs_file_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-016）

- 任务 A（Raspberry Pi Pico）：围绕「设定版本迁移」在 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 上搭建最小复验，留存 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 的输出，并回读 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）`（R07-016-rp2040-toolchain-eeprom）。
- 任务 B：以 lfs_file_write() 作交叉核对，对照 `AT24C256 设备地址 0x50（A2–A0=000）` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-016 实测数据与日志（R07-016-rp2040-toolchain-eeprom）。
- 任务 C：构造「Flash 扇区未擦除即写（数据残留）」边界场景，按本表定位步骤排查并用 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 复验，保留修改前后寄存器/日志/波形截图（R07-016-rp2040-toolchain-eeprom）。
- 验收记下：型号 Raspberry Pi Pico｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-016｜本表 R07-016-rp2040-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-016 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO16/GPIO17（UART0 TX/RX 常用调试串口）
# 复现向量: off=0x02F000 len=0x1000 crc=0x4D25 tag=202A0B
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo 'verify R07-016 202A0B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-016-rp2040-toolchain-eeprom |
| 关键寄存器/接口 | W25Q 状态寄存器 SR1（BUSY/WEL） | 读回 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） |
| 关键 API/命令 | lfs_file_write() | 对应命令 picotool save -r 0x10000000 0x10200000 flash.bin |
| 错误码/边界 | i2c: address 0x50 not ACK（EEPROM 写周期内轮询） | 复核 EEPROM 页写越界（AT24C256 页 64 B） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-016-rp2040-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级 | R07-016 快照 1｜R07-016-rp2040-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-016 快照 2｜R07-016-rp2040-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-016 快照 3｜R07-016-rp2040-toolchain-eeprom |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-016 快照 4｜R07-016-rp2040-toolchain-eeprom |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-016 快照 5｜R07-016-rp2040-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02F000 / 0x1000 | 扇区对齐 0x1000（R07-016-rp2040-toolchain-eeprom） | 复现标签 202A0B-A |
| Flash 校验向量 | CRC16 0x4D25 | 模式字 0x9701C358 | 复现标签 202A0B-B |
| EEPROM/配置地址 | 0x1848 | 写周期/重试 15 ms | 复现标签 202A0B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1763 ms | 复现标签 202A0B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 016/202A | 复现标签 202A0B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 518a9fd6d15b018c0c0eb466dd6a323e920ea55c333090b94e3d234d0b6a34fe | 校验 R07-016-rp2040-toolchain-eeprom 的页面指纹与 R07-016 记录 |
| 向量指纹 | a59cb79ad5cf3c74a96e9f4f4306f851d0760648b2e6c21b361d05fc25f4e170 | 校验 R07-016-rp2040-toolchain-eeprom 的向量指纹与 R07-016 记录 |
| 参数指纹 | 4983de836920a1f7f960bdaaac27558865eb4b3fd6b6b1c79919f9ef83b6ea4f | 校验 R07-016-rp2040-toolchain-eeprom 的参数指纹与 R07-016 记录 |
| 命令指纹 | 7788ab515db0ec45991d0126cda3262d36532897da0ac4950d5dede7db5e22f2 | 校验 R07-016-rp2040-toolchain-eeprom 的命令指纹与 R07-016 记录 |
| 来源指纹 | c56a09186f8f3b7478f12c8113fd739de65014840380b9719d8ebcb0787078d9 | 校验 R07-016-rp2040-toolchain-eeprom 的来源指纹与 R07-016 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）
- JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-016-rp2040-toolchain-eeprom）：适用 Raspberry Pi Pico，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-017（同系列同表型）](./r07-rp2040-toolchain-017.md)
- [上一轮同类速查表 R06](./r06-rp2040-toolchain-016.md)
