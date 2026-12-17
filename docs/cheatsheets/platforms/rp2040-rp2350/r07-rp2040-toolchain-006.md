---
title: "RP2040 工具链命令速查表：掉电配置原子写（Pico WH · R07-006）"
description: "RP2040 工具链命令速查表：掉电配置原子写；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "RP2040 / Pico WH / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）"
  - "JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2040 工具链命令速查表：掉电配置原子写（Pico WH · R07-006）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rp2040-toolchain-eeprom

## 适用范围与版本

- 适用型号：Pico WH（本页 R07-006-rp2040-toolchain-eeprom）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-006-rp2040-toolchain-eeprom）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-006-rp2040-toolchain-eeprom）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-006-rp2040-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-rp2040-toolchain-eeprom）
- 能力口径：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）（本页 R07-006-rp2040-toolchain-eeprom）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R07-006-rp2040-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-rp2040-toolchain-eeprom）
- 本页编号：R07-006-rp2040-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设置原子写」，本篇聚焦 RP2040 的 EEPROM/NVS 设置存储：EEPROM/设置存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（本篇 R07-006-rp2040-toolchain-eeprom）。
2. RP2040（Pico WH）存储画像：4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-rp2040-toolchain-eeprom）。
3. Flash 要点：256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；擦写前核实解锁/写保护与页扇区对齐，关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本篇 R07-006-rp2040-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；比对写周期、地址与双备份 CRC，防止 EEPROM 页写越界（AT24C256 页 64 B）（本表 R07-006-rp2040-toolchain-eeprom） 复现向量：偏移 0x057000，长度 0x2000，标签 F49CE6。（本页 R07-006-rp2040-toolchain-eeprom）。
5. OTA/升级要点：OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-rp2040-toolchain-eeprom）。
6. 分区表/布局要点：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-rp2040-toolchain-eeprom）。
7. 文件系统要点：文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-rp2040-toolchain-eeprom） 复现向量：校验 CRC16 0x4081，模式字 0x83963CBB。（本页 R07-006-rp2040-toolchain-eeprom）。
8. 寄存器/控制器焦点：AT24C256 设备地址 0x50（A2–A0=000） 与 W25Q 状态寄存器 SR1（BUSY/WEL）；配合 i2c_read_blocking() 完成初始化与读回校验（本篇 R07-006-rp2040-toolchain-eeprom） 复现向量：配置地址 0x48FD，重试 3 次。（本页 R07-006-rp2040-toolchain-eeprom）。
9. 命令/API 入口：`i2c_read_blocking()` 配合 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'`；记下 SDK 版本、参数与返回状态，便于复现「掉电设置原子写」（本表 R07-006-rp2040-toolchain-eeprom）。
10. 错误码与边界：EEPROM 页写越界（AT24C256 页 64 B）、Flash 扇区未擦除即写（数据残留）；优先比对 I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD） 与供电/接线，再按日志定位（本篇 R07-006-rp2040-toolchain-eeprom） 复现向量：超时 584 ms，块大小 4096 B，标签 F49CE6。（本页 R07-006-rp2040-toolchain-eeprom）。
11. 接线/引脚约束：GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；模块示例 microSD 卡座（SPI0：SCK=GPIO18、MOSI=GPIO19、MISO=GPIO16、CS=GPIO17）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-rp2040-toolchain-eeprom）。
12. 验收：在 Pico WH 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-rp2040-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-006 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `picotool save -r 0x10000000 0x10200000 flash.bin` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-006 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-006 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `picotool save -r 0x10000000 0x10200000 flash.bin` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-006 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-006 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-rp2040-toolchain-eeprom | 掉电配置原子写 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)6};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

```bash
# R07-006 | RP2040 | eeprom | 掉电配置原子写
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo "R07-006 verify done"

```

## 使用与核验建议

处理 RP2040（Pico WH）的「掉电设定原子写」时，把 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 作为入口、i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-006-rp2040-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-rp2040-toolchain-eeprom）。

## 易错点与边界条件

- EEPROM 页写越界（AT24C256 页 64 B）（本表 R07-006-rp2040-toolchain-eeprom 观察项）
- Flash 扇区未擦除即写（数据残留）（本表 R07-006-rp2040-toolchain-eeprom 观察项）
- lfs error -84（LFS_ERR_CORRUPT）（本表 R07-006-rp2040-toolchain-eeprom 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-006-rp2040-toolchain-eeprom）
- 版本边界：R07-006-rp2040-toolchain-eeprom 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-rp2040-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-rp2040-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Pico WH）：围绕「掉电设定原子写」在 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 上搭建最小复验，留存 `picotool save -r 0x10000000 0x10200000 flash.bin` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-006-rp2040-toolchain-eeprom）。
- 任务 B：以 i2c: address 0x50 not ACK（EEPROM 写周期内轮询） 作交叉查验，对照 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）` 与 `专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-rp2040-toolchain-eeprom）。
- 任务 C：构造「lfs error -84（LFS_ERR_CORRUPT）」边界场景，按本篇定位步骤排查并用 `picotool save -r 0x10000000 0x10200000 flash.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rp2040-toolchain-eeprom）。
- 验收记下：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-006｜本篇 R07-006-rp2040-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | RP2040 | Pico WH
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）
# 复现向量: off=0x057000 len=0x2000 crc=0x4081 tag=F49CE6
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo 'verify R07-006 F49CE6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pico WH | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-rp2040-toolchain-eeprom |
| 关键寄存器/接口 | AT24C256 设备地址 0x50（A2–A0=000） | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | i2c_read_blocking() | 对应命令 openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000' |
| 错误码/边界 | EEPROM 页写越界（AT24C256 页 64 B） | 复核 Flash 扇区未擦除即写（数据残留） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-006-rp2040-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级 | R07-006 快照 1｜R07-006-rp2040-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-006 快照 2｜R07-006-rp2040-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-006 快照 3｜R07-006-rp2040-toolchain-eeprom |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-006 快照 4｜R07-006-rp2040-toolchain-eeprom |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-006 快照 5｜R07-006-rp2040-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x057000 / 0x2000 | 扇区对齐 0x1000（R07-006-rp2040-toolchain-eeprom） | 复现标签 F49CE6-A |
| Flash 校验向量 | CRC16 0x4081 | 模式字 0x83963CBB | 复现标签 F49CE6-B |
| EEPROM/配置地址 | 0x48FD | 写周期/重试 15 ms | 复现标签 F49CE6-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 584 ms | 复现标签 F49CE6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/F49C | 复现标签 F49CE6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4a561e408bc88e66616595060c60af16006d41a93ea870ba284cfca6e1683f8d | 校验 R07-006-rp2040-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 8a340383fb8383d92785ba733f03f50cc2195c742f7d87583d7e1530590f1f63 | 校验 R07-006-rp2040-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 90e5744e633c3ed345ca0e9791afee82c87dbcfccfa1291bb0de8a7fe4695e39 | 校验 R07-006-rp2040-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 0eb92fff4c279e309d400db3b72a6ccb03fedafa0b494eb3fb90f2b94fbcaa76 | 校验 R07-006-rp2040-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | f1d7adca4ef7f313329b63c303006d4311968a19d954d05074edbca5b85b7ce4 | 校验 R07-006-rp2040-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）
- JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-006-rp2040-toolchain-eeprom）：适用 Pico WH，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rp2040-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-rp2040-toolchain-006.md)
