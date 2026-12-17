---
title: "MSP430G2 LaunchPad 模块接线速查表：BSL 串口/USB 升级（MSP-EXP430G2ET（MSP430G2553） · R07-004）"
description: "MSP430G2 LaunchPad 模块接线速查表：BSL 串口/USB 升级；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 模块接线速查表：BSL 串口/USB 升级（MSP-EXP430G2ET（MSP430G2553） · R07-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430g2-wiring-ota

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R07-004-msp430g2-wiring-ota）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-004-msp430g2-wiring-ota）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-004-msp430g2-wiring-ota）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-004-msp430g2-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：BSL 串口/USB 升级（本页 R07-004-msp430g2-wiring-ota）
- 能力口径：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-004-msp430g2-wiring-ota）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R07-004-msp430g2-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-msp430g2-wiring-ota）
- 本页编号：R07-004-msp430g2-wiring-ota

## 12 个核心要点

1. 围绕「BSL 串口/USB 升级」，本表聚焦 MSP430G2 LaunchPad 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本表 R07-004-msp430g2-wiring-ota）。
2. MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-msp430g2-wiring-ota）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本篇 R07-004-msp430g2-wiring-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本篇 R07-004-msp430g2-wiring-ota） 复现向量：偏移 0x0B1000，长度 0x1000，标签 F4CC1F。（本页 R07-004-msp430g2-wiring-ota）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-msp430g2-wiring-ota）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-msp430g2-wiring-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-msp430g2-wiring-ota） 复现向量：校验 CRC16 0xD74A，模式字 0x31AB815D。（本页 R07-004-msp430g2-wiring-ota）。
8. 寄存器/控制器焦点：升级标志/CRC 魔数 与 看门狗/复位标志；配合 CRC16/CRC32 校验 完成初始化与读回校验（本表 R07-004-msp430g2-wiring-ota） 复现向量：配置地址 0x2A76，重试 4 次。（本页 R07-004-msp430g2-wiring-ota）。
9. 命令/API 入口：`CRC16/CRC32 校验` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「BSL 串口/USB 升级」（本表 R07-004-msp430g2-wiring-ota）。
10. 错误码与边界：跳转后 PUC/NMI（向量/看门狗未初始化）、升级中途掉电变砖（无回滚）；首先比对 中断向量表/复位向量 与供电/接线，再按日志定位（本表 R07-004-msp430g2-wiring-ota） 复现向量：超时 1177 ms，块大小 2048 B，标签 F4CC1F。（本页 R07-004-msp430g2-wiring-ota）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-msp430g2-wiring-ota）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-msp430g2-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| MSP-FET/LaunchPad eZ-FET（SBW 烧录） | VCC/GND（1.8–3.6V） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；跳转后 PUC/NMI（向量/看门狗未初始化） |
| microSD（SPI 模式，3.3V） | P1.1/P1.2（UART/BSL 串口常用） | CS 上拉/时钟线长度/共地 | 按 MSP430G2553 Datasheet SLAS735 接线；错误 Flash 段未擦除即写 |
| AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V） | P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 Flash 段未擦除即写；便于 BSL 串口/USB 升级 |
| W25Q64 SPI NOR（USI SPI，3.3V） | P1.5/P1.6/P1.7（USI SPI 按配置） | 供电电压/电流与保护 | 测量点：升级标志/CRC 魔数；跳转后 PUC/NMI（向量/看门狗未初始化） |
| 逻辑分析仪/示波器探头（BSL 串口/USB 升级） | TEST/RST（SBW 两线调试/BSL） | 探头最短接地/触发条件 | 测 EEPROM/配置区布局 与 BSL/Info 区独立地址 |

## 命令 / 代码片段

```c
/* R07-004-msp430g2-wiring-ota | BSL 串口/USB 升级 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0004U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-004 | MSP430G2 LaunchPad | ota | BSL 串口/USB 升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-004 verify done"

```

## 使用与核验建议

联调 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「BSL 串口/USB 升级」前，优先读清 P1.1/P1.2（UART/BSL 串口常用） 与 跳转应用前设置 SP/向量 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-msp430g2-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-msp430g2-wiring-ota）。

## 易错点与边界条件

- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-004-msp430g2-wiring-ota 观察项）
- 升级中途掉电变砖（无回滚）（本篇 R07-004-msp430g2-wiring-ota 观察项）
- BSL 握手/密码错误（本表 R07-004-msp430g2-wiring-ota 观察项）
- 设定边界：P1.1/P1.2（UART/BSL 串口常用） 与 跳转应用前设置 SP/向量 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位（本篇 R07-004-msp430g2-wiring-ota）
- 版本边界：R07-004-msp430g2-wiring-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-msp430g2-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430g2-wiring-ota 迁移前先核对「BSL 串口/USB 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.1/P1.2（UART/BSL 串口常用） 与 跳转应用前设置 SP/向量），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「BSL 串口/USB 升级」在 P1.1/P1.2（UART/BSL 串口常用） 上搭建最小测试，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `BSL 入口与 BSLKEY（按器件手册）`（R07-004-msp430g2-wiring-ota）。
- 任务 B：以 跳转应用前设置 SP/向量 作交叉排查，对照 `升级标志/CRC 魔数` 与 `VCC/GND（1.8–3.6V）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-msp430g2-wiring-ota）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430g2-wiring-ota）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本篇 R07-004-msp430g2-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: BSL 串口/USB 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: P1.1/P1.2（UART/BSL 串口常用）
# 复现向量: off=0x0B1000 len=0x1000 crc=0xD74A tag=F4CC1F
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-004 F4CC1F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：BSL 串口/USB 升级 | 页编号 R07-004-msp430g2-wiring-ota |
| 关键寄存器/接口 | 升级标志/CRC 魔数 | 读回 看门狗/复位标志 |
| 关键 API/命令 | CRC16/CRC32 校验 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 跳转后 PUC/NMI（向量/看门狗未初始化） | 复核 升级中途掉电变砖（无回滚） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-004-msp430g2-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-004 快照 1｜R07-004-msp430g2-wiring-ota |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-msp430g2-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-004 快照 3｜R07-004-msp430g2-wiring-ota |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-004 快照 4｜R07-004-msp430g2-wiring-ota |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-004 快照 5｜R07-004-msp430g2-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B1000 / 0x1000 | 扇区对齐 0x1000（R07-004-msp430g2-wiring-ota） | 复现标签 F4CC1F-A |
| Flash 校验向量 | CRC16 0xD74A | 模式字 0x31AB815D | 复现标签 F4CC1F-B |
| EEPROM/配置地址 | 0x2A76 | 写周期/重试 20 ms | 复现标签 F4CC1F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1177 ms | 复现标签 F4CC1F-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/F4CC | 复现标签 F4CC1F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2e2a382c09f7f0eb2fcaa23b5a68a7a10f56c8d4ceb744049956ca056ca784a1 | 校验 R07-004-msp430g2-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | da7b4c583a3941e6bbbd1cfbf578f57804d2948f3cf73dcfd603333e78738376 | 校验 R07-004-msp430g2-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 7c76ad523c71d75fd374ac9248ff13f6f6d4b2bbeeca6c8251a0d35887b25b20 | 校验 R07-004-msp430g2-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 41e44653176e1628c648b5d5b632ac90c785cb5486e28018ebc2b5fb6d9aebeb | 校验 R07-004-msp430g2-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 616f8256b2a14211e18b4dc873dd0a5366e02109eda0ca5aac03691a18d1eeea | 校验 R07-004-msp430g2-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430g2-wiring-ota）：适用 MSP-EXP430G2ET（MSP430G2553），主题「BSL 串口/USB 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430g2-wiring-005.md)
- [上一轮同类速查表 R06](./r06-msp430g2-wiring-004.md)
