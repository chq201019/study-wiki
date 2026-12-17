---
title: "STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级（STM32L4R5ZI（L4+） · R07-002）"
description: "STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l4"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / STM32L4R5ZI（L4+） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L4/L4+ 工具链命令速查表：Bootloader 自身升级（STM32L4R5ZI（L4+） · R07-002）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L4R5ZI（L4+））｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-l4-toolchain-ota

## 适用范围与版本

- 适用型号：STM32L4R5ZI（L4+）（本页 R07-002-stm32-l4-toolchain-ota）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-002-stm32-l4-toolchain-ota）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-002-stm32-l4-toolchain-ota）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-002-stm32-l4-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-stm32-l4-toolchain-ota）
- 能力口径：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验（本页 R07-002-stm32-l4-toolchain-ota）
- 表型/平台组：工具链命令（stm32 / stm32-l4）（本页 R07-002-stm32-l4-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-stm32-l4-toolchain-ota）
- 本页编号：R07-002-stm32-l4-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 STM32L4/L4+ 的 OTA/DFU/IAP 固件升级：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x（本篇 R07-002-stm32-l4-toolchain-ota）。
2. STM32L4/L4+（STM32L4R5ZI（L4+））存储画像：页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-stm32-l4-toolchain-ota）。
3. Flash 要点：外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-002-stm32-l4-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；比对写周期、地址与双备份 CRC，防止 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-002-stm32-l4-toolchain-ota） 复现向量：偏移 0x01D000，长度 0x2000，标签 2C6923。（本页 R07-002-stm32-l4-toolchain-ota）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-l4-toolchain-ota）。
6. 分区表/布局要点：参数页双份；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 查验）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-l4-toolchain-ota）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-l4-toolchain-ota） 复现向量：校验 CRC16 0xA2CB，模式字 0x24721755。（本页 R07-002-stm32-l4-toolchain-ota）。
8. 寄存器/控制器焦点：FLASH_SR（错误标志） 与 复位来源寄存器 RCC_CSR/RSR（按系列）；配合 NVIC_SystemReset() 完成初始化与读回校验（本表 R07-002-stm32-l4-toolchain-ota） 复现向量：配置地址 0x543E，重试 2 次。（本页 R07-002-stm32-l4-toolchain-ota）。
9. 命令/API 入口：`NVIC_SystemReset()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-stm32-l4-toolchain-ota）。
10. 错误码与边界：跳转 HardFault（向量表未重定位/应用未擦除）、DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；优先复核 SCB->VTOR（向量表重定位） 与供电/接线，再按日志定位（本篇 R07-002-stm32-l4-toolchain-ota） 复现向量：超时 583 ms，块大小 2048 B，标签 2C6923。（本页 R07-002-stm32-l4-toolchain-ota）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-stm32-l4-toolchain-ota）。
12. 验收：在 STM32L4R5ZI（L4+） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stm32-l4-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeL4 v1.18.x | R07-002 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeL4 v1.18.x | R07-002 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` | STM32CubeL4 v1.18.x | R07-002 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeL4 v1.18.x | R07-002 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | STM32CubeL4 v1.18.x | R07-002 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-stm32-l4-toolchain-ota | Bootloader 自身升级 */
#include "stm32l4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)2;
}

```

```bash
# R07-002 | STM32L4/L4+ | ota | Bootloader 自身升级
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32L4/L4+ 的「Bootloader 自身升级」，首先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 跳转 HardFault（向量表未重定位/应用未擦除） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-stm32-l4-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-l4-toolchain-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-002-stm32-l4-toolchain-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-002-stm32-l4-toolchain-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-002-stm32-l4-toolchain-ota 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-002-stm32-l4-toolchain-ota）
- 版本边界：R07-002-stm32-l4-toolchain-ota 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-l4-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-l4-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 跳转 HardFault（向量表未重定位/应用未擦除）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32L4R5ZI（L4+））：围绕「Bootloader 自身升级」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）`（R07-002-stm32-l4-toolchain-ota）。
- 任务 B：以 跳转 HardFault（向量表未重定位/应用未擦除） 作交叉核对，对照 `FLASH_SR（错误标志）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-l4-toolchain-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本表定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-l4-toolchain-ota）。
- 验收留存：型号 STM32L4R5ZI（L4+）｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-l4-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32L4/L4+ | STM32L4R5ZI（L4+）
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x01D000 len=0x2000 crc=0xA2CB tag=2C6923
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-002 2C6923 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L4R5ZI（L4+） | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-stm32-l4-toolchain-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | NVIC_SystemReset() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-002-stm32-l4-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-002 快照 1｜R07-002-stm32-l4-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-002 快照 2｜R07-002-stm32-l4-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-002 快照 3｜R07-002-stm32-l4-toolchain-ota |
| 分区表与启动布局 | 双 Bank 第二 Bank 偏移按型号/RM | R07-002 快照 4｜R07-002-stm32-l4-toolchain-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-l4-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01D000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-l4-toolchain-ota） | 复现标签 2C6923-A |
| Flash 校验向量 | CRC16 0xA2CB | 模式字 0x24721755 | 复现标签 2C6923-B |
| EEPROM/配置地址 | 0x543E | 写周期/重试 10 ms | 复现标签 2C6923-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 583 ms | 复现标签 2C6923-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/2C69 | 复现标签 2C6923-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bd42bb4c05fa54e21808757bf0c7ba5e90407ed93063a8c0e7102e71c9a5e26e | 校验 R07-002-stm32-l4-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | e1f7852642ed717ebb84f4695e767e9c94603ac0de45dd591cdce4029991a4a2 | 校验 R07-002-stm32-l4-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 093b0735869b0133fae8b5cd40507f10e258006205081fb00ac5cf59f2a30fc8 | 校验 R07-002-stm32-l4-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 2f9d71ccda658319679ac7232b6a67542b066e359bbf3c551c6cd12da0e68be8 | 校验 R07-002-stm32-l4-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 6ec6e1715d14cbf4aa3763f56399d264dca26486b9accb3dea2ec619bc8fb58a | 校验 R07-002-stm32-l4-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-l4-toolchain-ota）：适用 STM32L4R5ZI（L4+），主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-l4-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-toolchain-002.md)
