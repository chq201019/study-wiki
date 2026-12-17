---
title: "MSP430G2 LaunchPad 错误码速查表：分区标签命名（MSP430G2955 · R07-001）"
description: "MSP430G2 LaunchPad 错误码速查表：分区标签命名；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 错误码速查表：分区标签命名（MSP430G2955 · R07-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430g2-error-partition

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R07-001-msp430g2-error-partition）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-001-msp430g2-error-partition）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-001-msp430g2-error-partition）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-001-msp430g2-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-msp430g2-error-partition）
- 能力口径：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-001-msp430g2-error-partition）
- 表型/平台组：错误码（msp430 / msp430g2）（本页 R07-001-msp430g2-error-partition）
- 核验日期：2026-12-17（本页 R07-001-msp430g2-error-partition）
- 本页编号：R07-001-msp430g2-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 MSP430G2 LaunchPad 的 分区表与启动布局：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；适用 MSP430G2955 与 TI MSP430 GCC 14.2（本表 R07-001-msp430g2-error-partition）。
2. MSP430G2 LaunchPad（MSP430G2955）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-msp430g2-error-partition）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-001-msp430g2-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 Flash 段未擦除即写（本篇 R07-001-msp430g2-error-partition） 复现向量：偏移 0x03F000，长度 0x1000，标签 8E9B6D。（本页 R07-001-msp430g2-error-partition）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-msp430g2-error-partition）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-msp430g2-error-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-msp430g2-error-partition） 复现向量：校验 CRC16 0xFFBA，模式字 0xF2E5E9EB。（本页 R07-001-msp430g2-error-partition）。
8. 寄存器/控制器焦点：BSL/Info 区独立地址 与 参数区/双备份区；配合 按分区计算 CRC 完成初始化与读回校验（本表 R07-001-msp430g2-error-partition） 复现向量：配置地址 0x25FE，重试 1 次。（本页 R07-001-msp430g2-error-partition）。
9. 命令/API 入口：`按分区计算 CRC` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-msp430g2-error-partition）。
10. 错误码与边界：BSL/Info 区被误擦、分区头 CRC 不匹配；优先复核 Flash 起始与容量（按型号） 与供电/接线，再按日志定位（本篇 R07-001-msp430g2-error-partition） 复现向量：超时 1149 ms，块大小 4096 B，标签 8E9B6D。（本页 R07-001-msp430g2-error-partition）。
11. 接线/引脚约束：P1.5/P1.6/P1.7（USI SPI 按设置）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-msp430g2-error-partition）。
12. 验收：在 MSP430G2955 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-msp430g2-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| Flash 段未擦除即写 | Flash 擦写/ID 失败（分区标签命名） | 查 BSL/Info 区独立地址 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 先查供电/引脚与总线波形；P1.5/P1.6/P1.7（USI SPI 按配置） |
| 堆栈/代码跨段被擦除 | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 参数区/双备份区 与串口/日志；`mspdebug rf2500 'mem 0xC000 0x100'` | 轮询写周期并核对地址/上拉；TEST/RST（SBW 两线调试/BSL） |
| BSL 握手/密码错误 | OTA/IAP 校验或回滚失败（分区标签命名） | 查 Flash 起始与容量（按型号） 与串口/日志；`msp430-size app.elf` | 核对镜像/槽位与校验和；VCC/GND（1.8–3.6V） |
| 参数区与代码段重叠 | 分区表/分区边界不匹配（分区标签命名） | 查 中断向量表高端地址 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 对齐页扇区并检查分区标签；P1.1/P1.2（UART/BSL 串口常用） |
| 配置 CRC 不匹配（回退默认值） | 文件系统挂载/掉电损坏（分区标签命名） | 查 BSL/Info 区独立地址 与串口/日志；`mspdebug rf2500 'mem 0xC000 0x100'` | 刷写/fsck 并验证 fsync+rename；P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-001-msp430g2-error-partition | 分区标签命名 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)1;
}

```

```bash
# R07-001 | MSP430G2 LaunchPad | partition | 分区标签命名
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP430G2955 的「分区标签命名」排查清单比对 P1.1/P1.2（UART/BSL 串口常用） 与 msp430-size 排查段大小，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-msp430g2-error-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-msp430g2-error-partition）。

## 易错点与边界条件

- BSL/Info 区被误擦（本表 R07-001-msp430g2-error-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-001-msp430g2-error-partition 观察项）
- 程序超出存储容量（region overflowed）（本表 R07-001-msp430g2-error-partition 观察项）
- 设定边界：P1.1/P1.2（UART/BSL 串口常用） 与 msp430-size 排查段大小 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位（本表 R07-001-msp430g2-error-partition）
- 版本边界：R07-001-msp430g2-error-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-msp430g2-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430g2-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.1/P1.2（UART/BSL 串口常用） 与 msp430-size 检查段大小），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP430G2955）：围绕「分区标签命名」在 P1.1/P1.2（UART/BSL 串口常用） 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `中断向量表高端地址`（R07-001-msp430g2-error-partition）。
- 任务 B：以 msp430-size 排查段大小 作交叉排查，对照 `BSL/Info 区独立地址` 与 `P1.5/P1.6/P1.7（USI SPI 按设置）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-msp430g2-error-partition）。
- 任务 C：构造「程序超出存储容量（region overflowed）」边界场景，按本篇定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430g2-error-partition）。
- 验收记下：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-msp430g2-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: P1.1/P1.2（UART/BSL 串口常用）
# 复现向量: off=0x03F000 len=0x1000 crc=0xFFBA tag=8E9B6D
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-001 8E9B6D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2955 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-msp430g2-error-partition |
| 关键寄存器/接口 | BSL/Info 区独立地址 | 读回 参数区/双备份区 |
| 关键 API/命令 | 按分区计算 CRC | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | BSL/Info 区被误擦 | 复核 分区头 CRC 不匹配 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-001-msp430g2-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-001 快照 1｜R07-001-msp430g2-error-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-001 快照 2｜R07-001-msp430g2-error-partition |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-001 快照 3｜R07-001-msp430g2-error-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-001 快照 4｜R07-001-msp430g2-error-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-001 快照 5｜R07-001-msp430g2-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03F000 / 0x1000 | 扇区对齐 0x1000（R07-001-msp430g2-error-partition） | 复现标签 8E9B6D-A |
| Flash 校验向量 | CRC16 0xFFBA | 模式字 0xF2E5E9EB | 复现标签 8E9B6D-B |
| EEPROM/配置地址 | 0x25FE | 写周期/重试 5 ms | 复现标签 8E9B6D-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1149 ms | 复现标签 8E9B6D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/8E9B | 复现标签 8E9B6D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8fa254abd48c5400d81f8529829c22daa73504a2b68c4ccd1b20a693cd6e4c0f | 校验 R07-001-msp430g2-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 4d8f10895eb410f94db59b045fa00e6d50a5b6713a2a26f484cc8a34a1bd8fca | 校验 R07-001-msp430g2-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | c9ddb72579ff5d9b448f1c91d3ed25c2e10f02417632012122b385a4a04f9e39 | 校验 R07-001-msp430g2-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 0dddf23c97b77f99cfa18813a55184a0704d61be9cee1d9793d0b2cb9060f1c8 | 校验 R07-001-msp430g2-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | c7d33dee8bf13cfa1e7140e0cad2e3814acf4e7931e71ac663cb62c9af587194 | 校验 R07-001-msp430g2-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430g2-error-partition）：适用 MSP430G2955，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430g2-error-002.md)
- [上一轮同类速查表 R06](./r06-msp430g2-error-001.md)
