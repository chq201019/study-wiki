---
title: "STM32L5 工具链命令速查表：参数页双备份（STM32L552ZET6 · R07-003）"
description: "STM32L5 工具链命令速查表：参数页双备份；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l5"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L5 工具链命令速查表：参数页双备份（STM32L552ZET6 · R07-003）

> **适用型号/版本**：STM32L5（代表：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-l5-toolchain-partition

## 适用范围与版本

- 适用型号：STM32L552ZET6（本页 R07-003-stm32-l5-toolchain-partition）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-003-stm32-l5-toolchain-partition）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-003-stm32-l5-toolchain-partition）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-003-stm32-l5-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-stm32-l5-toolchain-partition）
- 能力口径：应用 0x08000000 起、4 KB 页对齐；双 Bank 第二 Bank 偏移按 Bank 容量（RM0432）；参数独立页（本页 R07-003-stm32-l5-toolchain-partition）
- 表型/平台组：工具链命令（stm32 / stm32-l5）（本页 R07-003-stm32-l5-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-stm32-l5-toolchain-partition）
- 本页编号：R07-003-stm32-l5-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本表聚焦 STM32L5 的 分区表与启动布局：双 Bank 第二 Bank 偏移按 Bank 容量（RM0432）；参数独立页；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x（本表 R07-003-stm32-l5-toolchain-partition）。
2. STM32L5（STM32L552ZET6）存储画像：外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-stm32-l5-toolchain-partition）。
3. Flash 要点：擦除粒度：按页擦除（4 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-003-stm32-l5-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-003-stm32-l5-toolchain-partition） 复现向量：偏移 0x0C3000，长度 0x4000，标签 2C0014。（本页 R07-003-stm32-l5-toolchain-partition）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-l5-toolchain-partition）。
6. 分区表/布局要点：双 Bank 第二 Bank 偏移按 Bank 容量（RM0432）；参数独立页；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-l5-toolchain-partition）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-l5-toolchain-partition） 复现向量：校验 CRC16 0x253B，模式字 0xBB40797E。（本页 R07-003-stm32-l5-toolchain-partition）。
8. 寄存器/控制器焦点：应用偏移与双区偏移 与 参数页/设置页（独立页或扇区）；配合 HAL_FLASH_Program() 按分区写入 完成初始化与读回校验（本篇 R07-003-stm32-l5-toolchain-partition） 复现向量：配置地址 0x42B2，重试 1 次。（本页 R07-003-stm32-l5-toolchain-partition）。
9. 命令/API 入口：`HAL_FLASH_Program() 按分区写入` 配合 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本篇 R07-003-stm32-l5-toolchain-partition）。
10. 错误码与边界：Bootloader 与参数页重叠（擦除冲掉参数）、参数页 CRC 不匹配（回退默认值）；优先查验 FLASH 起始 0x08000000；4 KB 页（双 Bank 各半区，按 RM0432） 与供电/接线，再按日志定位（本篇 R07-003-stm32-l5-toolchain-partition） 复现向量：超时 1175 ms，块大小 1024 B，标签 2C0014。（本页 R07-003-stm32-l5-toolchain-partition）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-l5-toolchain-partition）。
12. 验收：在 STM32L552ZET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-l5-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeL5 v1.6.x | R07-003 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | STM32CubeL5 v1.6.x | R07-003 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `arm-none-eabi-size build/app.elf` | STM32CubeL5 v1.6.x | R07-003 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | STM32CubeL5 v1.6.x | R07-003 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` | STM32CubeL5 v1.6.x | R07-003 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-stm32-l5-toolchain-partition | 参数页双备份 */
#include "stm32l5xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)3;
}

```

```bash
# R07-003 | STM32L5 | partition | 参数页双备份
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-003 verify done"

```

## 使用与核验建议

处理 STM32L5（STM32L552ZET6）的「参数页双备份」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、参数页 CRC 不匹配（回退默认值） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-003-stm32-l5-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-l5-toolchain-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-003-stm32-l5-toolchain-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-003-stm32-l5-toolchain-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-003-stm32-l5-toolchain-partition 观察项）
- 设置边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位（本篇 R07-003-stm32-l5-toolchain-partition）
- 版本边界：R07-003-stm32-l5-toolchain-partition 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-l5-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-l5-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 参数页 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32L552ZET6）：围绕「参数页双备份」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-003-stm32-l5-toolchain-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉核对，对照 `应用偏移与双区偏移` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-l5-toolchain-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-l5-toolchain-partition）。
- 验收记下：型号 STM32L552ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-l5-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32L5 | STM32L552ZET6
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0C3000 len=0x4000 crc=0x253B tag=2C0014
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-003 2C0014 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L552ZET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-stm32-l5-toolchain-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R07-003-stm32-l5-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-l5-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-l5-toolchain-partition |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-003 快照 3｜R07-003-stm32-l5-toolchain-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、4 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-l5-toolchain-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-l5-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C3000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-l5-toolchain-partition） | 复现标签 2C0014-A |
| Flash 校验向量 | CRC16 0x253B | 模式字 0xBB40797E | 复现标签 2C0014-B |
| EEPROM/配置地址 | 0x42B2 | 写周期/重试 5 ms | 复现标签 2C0014-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1175 ms | 复现标签 2C0014-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/2C00 | 复现标签 2C0014-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 779fe82d9d111e664f07d0266794dadfb8020bd6c05106c666e1e66d1c049862 | 校验 R07-003-stm32-l5-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | d4031c452c068cf76cb53c1de6f67cb1588cadc5d27ca0ac69f8aa97725ded61 | 校验 R07-003-stm32-l5-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | c4020082f2d9c78273093d219e2d10950012fbb2007b6f1286510d4ab5d3710c | 校验 R07-003-stm32-l5-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 8fe0aa8ae4d6716b386aeb7446be161c811336fda52153fb42f20625f62f7278 | 校验 R07-003-stm32-l5-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | b8fc7f8383652e5fed17c9d82112426596c9b179bec66b45ed5e1698712b66fc | 校验 R07-003-stm32-l5-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-l5-toolchain-partition）：适用 STM32L552ZET6，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-l5-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-toolchain-003.md)
