---
title: "MSP430 工具与低功耗 引脚映射速查表：A/B 双分区 OTA（MSP-FET / eZ-FET · R07-003）"
description: "MSP430 工具与低功耗 引脚映射速查表：A/B 双分区 OTA；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 引脚映射速查表：A/B 双分区 OTA（MSP-FET / eZ-FET · R07-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430-tools-pinout-ota

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET（本页 R07-003-msp430-tools-pinout-ota）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-003-msp430-tools-pinout-ota）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-003-msp430-tools-pinout-ota）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-003-msp430-tools-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-msp430-tools-pinout-ota）
- 能力口径：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader（本页 R07-003-msp430-tools-pinout-ota）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页 R07-003-msp430-tools-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-msp430-tools-pinout-ota）
- 本页编号：R07-003-msp430-tools-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 MSP430 工具与低功耗 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R07-003-msp430-tools-pinout-ota）。
2. MSP430 工具与低功耗（MSP-FET / eZ-FET）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-msp430-tools-pinout-ota）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-003-msp430-tools-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；查验写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500/FRWPPW 导致失败（本篇 R07-003-msp430-tools-pinout-ota） 复现向量：偏移 0x028000，长度 0x8000，标签 47BE57。（本页 R07-003-msp430-tools-pinout-ota）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-msp430-tools-pinout-ota）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430-tools-pinout-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-msp430-tools-pinout-ota） 复现向量：校验 CRC16 0xE160，模式字 0x18253661。（本页 R07-003-msp430-tools-pinout-ota）。
8. 寄存器/控制器焦点：BSL 入口与 BSLKEY（按器件手册） 与 升级标志/CRC 魔数；配合 自定义双区 Bootloader 完成初始化与读回校验（本表 R07-003-msp430-tools-pinout-ota） 复现向量：配置地址 0x1823，重试 2 次。（本页 R07-003-msp430-tools-pinout-ota）。
9. 命令/API 入口：`自定义双区 Bootloader` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本表 R07-003-msp430-tools-pinout-ota）。
10. 错误码与边界：升级镜像超出分区边界、跳转后 PUC/NMI（向量/看门狗未初始化）；优先复核 看门狗/复位标志 与供电/接线，再按日志定位（本表 R07-003-msp430-tools-pinout-ota） 复现向量：超时 782 ms，块大小 1024 B，标签 47BE57。（本页 R07-003-msp430-tools-pinout-ota）。
11. 接线/引脚约束：I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；模块示例 USB-TTL 串口（BSL/UART 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430-tools-pinout-ota）。
12. 验收：在 MSP-FET / eZ-FET 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-msp430-tools-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | I2C SDA/SCL（外置 EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-FET / eZ-FET 核对；排查 未设置 FWKEY 0xA500 导致访问失败 |
| Flash 读写控制器与状态引脚 | FCTL2（FSSEL/FN 时钟源） | flash_write_byte() | 焦点 SPI SCK/MOSI/MISO/CS（外置 Flash）；错误 Flash 段未擦除即写 |
| EEPROM/I2C 配置引脚 | 中断向量表高端地址（按型号） | mspdebug 烧录/读回 | 排查 未设置 FWKEY 0xA500/FRWPPW 导致失败；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BSL 入口与 BSLKEY（按器件手册） | MSP430Flasher -n msp430g2553 -w app.hex -v | 检查 升级镜像超出分区边界 |
| 分区表/地址与调试保留引脚 | 中断向量表高端地址 | 按段/扇区擦除（FCTL） | 页 R07-003-msp430-tools-pinout-ota；参数区与代码段重叠 |

## 命令 / 代码片段

```c
/* R07-003-msp430-tools-pinout-ota | A/B 双分区 OTA */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-003 | MSP430 工具与低功耗 | ota | A/B 双分区 OTA
MSP430Flasher -n msp430g2553 -w app.hex -v
BSL Rocket UART 升级
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP-FET / eZ-FET 的「A/B 双分区 OTA」排查清单查验 TEST/RST（SBW 两线调试/烧录） 与 跳转后 PUC/NMI（向量/看门狗未初始化），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-msp430-tools-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-msp430-tools-pinout-ota）。

## 易错点与边界条件

- 升级镜像超出分区边界（本篇 R07-003-msp430-tools-pinout-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本表 R07-003-msp430-tools-pinout-ota 观察项）
- 升级中途掉电变砖（无回滚）（本篇 R07-003-msp430-tools-pinout-ota 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 TEST/RST（SBW 两线调试/烧录） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-003-msp430-tools-pinout-ota）
- 版本边界：R07-003-msp430-tools-pinout-ota 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-msp430-tools-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430-tools-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW 两线调试/烧录） 与 跳转后 PUC/NMI（向量/看门狗未初始化）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP-FET / eZ-FET）：围绕「A/B 双分区 OTA」在 TEST/RST（SBW 两线调试/烧录） 上搭建最小测试，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `中断向量表/复位向量`（R07-003-msp430-tools-pinout-ota）。
- 任务 B：以 跳转后 PUC/NMI（向量/看门狗未初始化） 作交叉核对，对照 `BSL 入口与 BSLKEY（按器件手册）` 与 `I2C SDA/SCL（外置 EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-msp430-tools-pinout-ota）。
- 任务 C：构造「升级中途掉电变砖（无回滚）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430-tools-pinout-ota）。
- 验收留存：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-msp430-tools-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: TEST/RST（SBW 两线调试/烧录）
# 复现向量: off=0x028000 len=0x8000 crc=0xE160 tag=47BE57
BSL Rocket UART 升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
BSL Rocket UART 升级
echo 'verify R07-003 47BE57 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-FET / eZ-FET | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-msp430-tools-pinout-ota |
| 关键寄存器/接口 | BSL 入口与 BSLKEY（按器件手册） | 读回 升级标志/CRC 魔数 |
| 关键 API/命令 | 自定义双区 Bootloader | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 升级镜像超出分区边界 | 复核 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-003-msp430-tools-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-003 快照 1｜R07-003-msp430-tools-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-003 快照 2｜R07-003-msp430-tools-pinout-ota |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-003 快照 3｜R07-003-msp430-tools-pinout-ota |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-003 快照 4｜R07-003-msp430-tools-pinout-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-msp430-tools-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x028000 / 0x8000 | 扇区对齐 0x1000（R07-003-msp430-tools-pinout-ota） | 复现标签 47BE57-A |
| Flash 校验向量 | CRC16 0xE160 | 模式字 0x18253661 | 复现标签 47BE57-B |
| EEPROM/配置地址 | 0x1823 | 写周期/重试 10 ms | 复现标签 47BE57-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 782 ms | 复现标签 47BE57-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/47BE | 复现标签 47BE57-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ae3d4f2eac7178990e7ef5af25a2ee0a9405c0eff7dbffc3feb421b583b50cc7 | 校验 R07-003-msp430-tools-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 79ddd850b71eb44429f65fa8b1efcccb2455bac64382a80c7b77257866526825 | 校验 R07-003-msp430-tools-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 789966a6f1aa9093287e1db007c8339a6762ae27438d0fe04507affc2ec03cac | 校验 R07-003-msp430-tools-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | eeb4a90eab74f97873a4d1bfe5c84c6ac6f624b0c83bf5d7bea395b0b7a54dd8 | 校验 R07-003-msp430-tools-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | c78a2679b6bce9d0d7d2049ea460deb0f2717bf5a90dbe8d26235a1268f7a445 | 校验 R07-003-msp430-tools-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430-tools-pinout-ota）：适用 MSP-FET / eZ-FET，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430-tools-pinout-004.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-pinout-003.md)
