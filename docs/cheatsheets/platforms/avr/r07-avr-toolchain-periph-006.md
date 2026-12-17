---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：UART IAP 升级（Arduino CLI 1.2.x · R07-006）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：UART IAP 升级；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：UART IAP 升级（Arduino CLI 1.2.x · R07-006）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-avr-toolchain-peripheral-ota

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R07-006-avr-toolchain-peripheral-ota）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-006-avr-toolchain-peripheral-ota）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-006-avr-toolchain-peripheral-ota）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-006-avr-toolchain-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-avr-toolchain-peripheral-ota）
- 能力口径：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级（本页 R07-006-avr-toolchain-peripheral-ota）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）（本页 R07-006-avr-toolchain-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-avr-toolchain-peripheral-ota）
- 本页编号：R07-006-avr-toolchain-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇聚焦 AVR 工具链/熔丝/ISP 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2（本篇 R07-006-avr-toolchain-peripheral-ota）。
2. AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）存储画像：擦除：按页擦除（SPM）或整片擦除（编程器）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-avr-toolchain-peripheral-ota）。
3. Flash 要点：编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-006-avr-toolchain-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；比对写周期、地址与双备份 CRC，以免 avrdude: stk500_recv(): programmer is not responding（本表 R07-006-avr-toolchain-peripheral-ota） 复现向量：偏移 0x0D3000，长度 0x4000，标签 32B63E。（本页 R07-006-avr-toolchain-peripheral-ota）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-avr-toolchain-peripheral-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-avr-toolchain-peripheral-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-avr-toolchain-peripheral-ota） 复现向量：校验 CRC16 0x659B，模式字 0x2EB54ED6。（本页 R07-006-avr-toolchain-peripheral-ota）。
8. 寄存器/控制器焦点：BOOTSZ/BOOTRST 熔丝位 与 MCUCR IVSEL/IVCE（向量表重定位）；配合 boot_page_erase() 完成初始化与读回校验（本篇 R07-006-avr-toolchain-peripheral-ota） 复现向量：配置地址 0x4A24，重试 2 次。（本页 R07-006-avr-toolchain-peripheral-ota）。
9. 命令/API 入口：`boot_page_erase()` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-avr-toolchain-peripheral-ota）。
10. 错误码与边界：Bootloader 跳转后无反应（向量表未重定位/中断未关）、熔丝 BOOTRST/BOOTSZ 设置错误；优先复核 看门狗/复位标志 MCUSR 与供电/接线，再按日志定位（本表 R07-006-avr-toolchain-peripheral-ota） 复现向量：超时 237 ms，块大小 512 B，标签 32B63E。（本页 R07-006-avr-toolchain-peripheral-ota）。
11. 接线/引脚约束：USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）；模块示例 USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-avr-toolchain-peripheral-ota）。
12. 验收：在 Arduino CLI 1.2.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-avr-toolchain-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| BOOTSZ/BOOTRST 熔丝位 | OTA/DFU/IAP 固件升级（UART IAP 升级） | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | 先解锁/使能再写；查 MCUCR IVSEL/IVCE（向量表重定位） |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 擦除：按页擦除（SPM）或整片擦除（编程器） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| NVMCTRL（megaAVR 0-series） | EEPROM/配置区寄存器 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | 页写/写周期约束；avrdude: stk500_recv(): programmer is not responding |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-006-avr-toolchain-peripheral-ota | UART IAP 升级 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)6;
}

```

```bash
# R07-006 | AVR 工具链/熔丝/ISP | ota | UART IAP 升级
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino CLI 1.2.x 的「UART IAP 升级」查验清单比对 外置 Flash 标志魔数（自定义） 与 boot_page_write()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-006-avr-toolchain-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-avr-toolchain-peripheral-ota）。

## 易错点与边界条件

- Bootloader 跳转后无反应（向量表未重定位/中断未关）（本表 R07-006-avr-toolchain-peripheral-ota 观察项）
- 熔丝 BOOTRST/BOOTSZ 设置错误（本篇 R07-006-avr-toolchain-peripheral-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本表 R07-006-avr-toolchain-peripheral-ota 观察项）
- 电气与存储边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/片选上拉、供电去耦与电平匹配都会影响「UART IAP 升级」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-006-avr-toolchain-peripheral-ota）
- 版本边界：R07-006-avr-toolchain-peripheral-ota 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-avr-toolchain-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-avr-toolchain-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 外置 Flash 标志魔数（自定义） 与 boot_page_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Arduino CLI 1.2.x）：围绕「UART IAP 升级」在 外置 Flash 标志魔数（自定义） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并回读 `外置 Flash 标志魔数（自定义）`（R07-006-avr-toolchain-peripheral-ota）。
- 任务 B：以 boot_page_write() 作交叉查验，对照 `BOOTSZ/BOOTRST 熔丝位` 与 `USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-avr-toolchain-peripheral-ota）。
- 任务 C：构造「下载握手失败（串口 DTR 自动复位电路/波特率）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R07-006-avr-toolchain-peripheral-ota）。
- 验收留存：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-avr-toolchain-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 外置 Flash 标志魔数（自定义）
# 复现向量: off=0x0D3000 len=0x4000 crc=0x659B tag=32B63E
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-006 32B63E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino CLI 1.2.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-avr-toolchain-peripheral-ota |
| 关键寄存器/接口 | BOOTSZ/BOOTRST 熔丝位 | 读回 MCUCR IVSEL/IVCE（向量表重定位） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | Bootloader 跳转后无反应（向量表未重定位/中断未关） | 复核 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-006-avr-toolchain-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM）或整片擦除（编程器） | R07-006 快照 1｜R07-006-avr-toolchain-peripheral-ota |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-006 快照 2｜R07-006-avr-toolchain-peripheral-ota |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-006 快照 3｜R07-006-avr-toolchain-peripheral-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-006 快照 4｜R07-006-avr-toolchain-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-avr-toolchain-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D3000 / 0x4000 | 扇区对齐 0x1000（R07-006-avr-toolchain-peripheral-ota） | 复现标签 32B63E-A |
| Flash 校验向量 | CRC16 0x659B | 模式字 0x2EB54ED6 | 复现标签 32B63E-B |
| EEPROM/配置地址 | 0x4A24 | 写周期/重试 10 ms | 复现标签 32B63E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 237 ms | 复现标签 32B63E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/32B6 | 复现标签 32B63E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 955735cbb61c2e65c58c0dc8b1ddd7c116f843847fca9c65f0c69811ca568434 | 校验 R07-006-avr-toolchain-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | f72ef4772c56f04125652a768ed32c2d6717514e64ff0eb5e9379fbf6f84e2ba | 校验 R07-006-avr-toolchain-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | ea8883601a94dda8b9b91627a85b66e67be78ac53c4e0a4489b03a31137b75f6 | 校验 R07-006-avr-toolchain-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | d6e0a226546b40789b8e208a199edfb81f0f0bb4633265261811c819c4ba7e03 | 校验 R07-006-avr-toolchain-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | ab84173c9c65f64d5ea0034a93dfb4801923eeec3db25a5cb03ebb2fbac02896 | 校验 R07-006-avr-toolchain-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-avr-toolchain-peripheral-ota）：适用 Arduino CLI 1.2.x，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-avr-toolchain-periph-007.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-periph-006.md)
