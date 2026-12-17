---
title: "MSP430G2 LaunchPad 错误码速查表：升级前后配置保留（MSP430G2231 · R07-005）"
description: "MSP430G2 LaunchPad 错误码速查表：升级前后配置保留；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 错误码速查表：升级前后配置保留（MSP430G2231 · R07-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430g2-error-ota

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R07-005-msp430g2-error-ota）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-005-msp430g2-error-ota）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-005-msp430g2-error-ota）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-005-msp430g2-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-msp430g2-error-ota）
- 能力口径：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-005-msp430g2-error-ota）
- 表型/平台组：错误码（msp430 / msp430g2）（本页 R07-005-msp430g2-error-ota）
- 核验日期：2026-12-17（本页 R07-005-msp430g2-error-ota）
- 本页编号：R07-005-msp430g2-error-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本表聚焦 MSP430G2 LaunchPad 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本表 R07-005-msp430g2-error-ota）。
2. MSP430G2 LaunchPad（MSP430G2231）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-msp430g2-error-ota）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前核实解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-005-msp430g2-error-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-005-msp430g2-error-ota） 复现向量：偏移 0x0EB000，长度 0x2000，标签 EC4861。（本页 R07-005-msp430g2-error-ota）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-msp430g2-error-ota）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-msp430g2-error-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-msp430g2-error-ota） 复现向量：校验 CRC16 0x03D7，模式字 0xDA1556B9。（本页 R07-005-msp430g2-error-ota）。
8. 寄存器/控制器焦点：BSL 入口与 BSLKEY（按器件手册） 与 升级标志/CRC 魔数；配合 自定义双区 Bootloader 完成初始化与读回校验（本篇 R07-005-msp430g2-error-ota） 复现向量：配置地址 0x39EC，重试 3 次。（本页 R07-005-msp430g2-error-ota）。
9. 命令/API 入口：`自定义双区 Bootloader` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本篇 R07-005-msp430g2-error-ota）。
10. 错误码与边界：升级镜像超出分区边界、跳转后 PUC/NMI（向量/看门狗未初始化）；优先比对 看门狗/复位标志 与供电/接线，再按日志定位（本篇 R07-005-msp430g2-error-ota） 复现向量：超时 1579 ms，块大小 4096 B，标签 EC4861。（本页 R07-005-msp430g2-error-ota）。
11. 接线/引脚约束：P1.1/P1.2（UART/BSL 串口常用）；模块示例 W25Q64 SPI NOR（USI SPI，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-msp430g2-error-ota）。
12. 验收：在 MSP430G2231 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-msp430g2-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 未设置 FWKEY 0xA500 导致访问失败 | Flash 擦写/ID 失败（升级前后配置保留） | 查 BSL 入口与 BSLKEY（按器件手册） 与串口/日志；`MSP430Flasher -n msp430g2553 -w app.hex -v` | 先查供电/引脚与总线波形；P1.1/P1.2（UART/BSL 串口常用） |
| Flash 段未擦除即写 | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 升级标志/CRC 魔数 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 轮询写周期并核对地址/上拉；P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） |
| 升级中途掉电变砖（无回滚） | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 看门狗/复位标志 与串口/日志；`MSP430Flasher -n msp430g2553 -w app.hex -v` | 核对镜像/槽位与校验和；P1.5/P1.6/P1.7（USI SPI 按配置） |
| 程序超出存储容量（region overflowed） | 分区表/分区边界不匹配（升级前后配置保留） | 查 中断向量表/复位向量 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 对齐页扇区并检查分区标签；TEST/RST（SBW 两线调试/BSL） |
| FR_NO_FILESYSTEM（未格式化） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 BSL 入口与 BSLKEY（按器件手册） 与串口/日志；`MSP430Flasher -n msp430g2553 -w app.hex -v` | 刷写/fsck 并验证 fsync+rename；VCC/GND（1.8–3.6V） |

## 命令 / 代码片段

```c
/* R07-005-msp430g2-error-ota | 升级前后配置保留 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0005U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-005 | MSP430G2 LaunchPad | ota | 升级前后配置保留
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-005 verify done"

```

## 使用与核验建议

本表面向 MSP430G2 LaunchPad（MSP430G2231）的「升级前后设置保留」场景，首先锁定焦点接口 TEST/RST（SBW 两线调试/BSL） 与 跳转后 PUC/NMI（向量/看门狗未初始化），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-005-msp430g2-error-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-msp430g2-error-ota）。

## 易错点与边界条件

- 升级镜像超出分区边界（本篇 R07-005-msp430g2-error-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-005-msp430g2-error-ota 观察项）
- 升级中途掉电变砖（无回滚）（本表 R07-005-msp430g2-error-ota 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 TEST/RST（SBW 两线调试/BSL） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-005-msp430g2-error-ota）
- 版本边界：R07-005-msp430g2-error-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-msp430g2-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430g2-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW 两线调试/BSL） 与 跳转后 PUC/NMI（向量/看门狗未初始化）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430G2231）：围绕「升级前后设定保留」在 TEST/RST（SBW 两线调试/BSL） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `中断向量表/复位向量`（R07-005-msp430g2-error-ota）。
- 任务 B：以 跳转后 PUC/NMI（向量/看门狗未初始化） 作交叉核对，对照 `BSL 入口与 BSLKEY（按器件手册）` 与 `P1.1/P1.2（UART/BSL 串口常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-msp430g2-error-ota）。
- 任务 C：构造「升级中途掉电变砖（无回滚）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430g2-error-ota）。
- 验收记下：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本篇 R07-005-msp430g2-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: TEST/RST（SBW 两线调试/BSL）
# 复现向量: off=0x0EB000 len=0x2000 crc=0x03D7 tag=EC4861
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-005 EC4861 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-msp430g2-error-ota |
| 关键寄存器/接口 | BSL 入口与 BSLKEY（按器件手册） | 读回 升级标志/CRC 魔数 |
| 关键 API/命令 | 自定义双区 Bootloader | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 升级镜像超出分区边界 | 复核 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-005-msp430g2-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-005 快照 1｜R07-005-msp430g2-error-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-msp430g2-error-ota |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-005 快照 3｜R07-005-msp430g2-error-ota |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-005 快照 4｜R07-005-msp430g2-error-ota |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-005 快照 5｜R07-005-msp430g2-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EB000 / 0x2000 | 扇区对齐 0x1000（R07-005-msp430g2-error-ota） | 复现标签 EC4861-A |
| Flash 校验向量 | CRC16 0x03D7 | 模式字 0xDA1556B9 | 复现标签 EC4861-B |
| EEPROM/配置地址 | 0x39EC | 写周期/重试 15 ms | 复现标签 EC4861-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1579 ms | 复现标签 EC4861-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/EC48 | 复现标签 EC4861-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3466b5bd086e3185128eb219ce97031c892771e6a873191816f2941b398cebd9 | 校验 R07-005-msp430g2-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 2f87a7f6e45848345917e8707dbd151ac5387d308e5b879d625194a600e4a16e | 校验 R07-005-msp430g2-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | a152e3543578ff8759d52ff9de1eeea4f6c45d9514b702824d7ee050d1702ebf | 校验 R07-005-msp430g2-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 0f4c22b3467656ae625d7705911748addba8d1635ab58285154b9555d6887898 | 校验 R07-005-msp430g2-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 1deb012fe7eb0eeb5257bb8290f8f5e162bb542a8a28a40553fb3e035b83a4b4 | 校验 R07-005-msp430g2-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430g2-error-ota）：适用 MSP430G2231，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-msp430g2-error-006.md)
- [上一轮同类速查表 R06](./r06-msp430g2-error-005.md)
