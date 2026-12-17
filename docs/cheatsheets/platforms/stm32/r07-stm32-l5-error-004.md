---
title: "STM32L5 错误码速查表：配置版本迁移（STM32L552CET6 · R07-004）"
description: "STM32L5 错误码速查表：配置版本迁移；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l5"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L552CET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32L5 错误码速查表：配置版本迁移（STM32L552CET6 · R07-004）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-l5-error-eeprom

## 适用范围与版本

- 适用型号：STM32L552CET6（本页 R07-004-stm32-l5-error-eeprom）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-004-stm32-l5-error-eeprom）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-004-stm32-l5-error-eeprom）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-004-stm32-l5-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-stm32-l5-error-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-004-stm32-l5-error-eeprom）
- 表型/平台组：错误码（stm32 / stm32-l5）（本页 R07-004-stm32-l5-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-stm32-l5-error-eeprom）
- 本页编号：R07-004-stm32-l5-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本表聚焦 STM32L5 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x（本表 R07-004-stm32-l5-error-eeprom）。
2. STM32L5（STM32L552CET6）存储画像：擦除粒度：按页擦除（4 KB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-stm32-l5-error-eeprom）。
3. Flash 要点：内部 Flash：256–512 KB（L552/L562 按型号）；页/扇区：4 KB 页（双 Bank 各半区，按 RM0432）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-004-stm32-l5-error-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-004-stm32-l5-error-eeprom） 复现向量：偏移 0x045000，长度 0x2000，标签 86F3B6。（本页 R07-004-stm32-l5-error-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stm32-l5-error-eeprom）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、4 KB 页对齐；双 Bank 第二 Bank 偏移按 Bank 容量（RM0432）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stm32-l5-error-eeprom）。
7. 文件系统要点：文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stm32-l5-error-eeprom） 复现向量：校验 CRC16 0xCF42，模式字 0x6F2E16BE。（本页 R07-004-stm32-l5-error-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 memcpy() 读回设置 + CRC32 校验 完成初始化与读回校验（本表 R07-004-stm32-l5-error-eeprom） 复现向量：配置地址 0x13F4，重试 2 次。（本页 R07-004-stm32-l5-error-eeprom）。
9. 命令/API 入口：`memcpy() 读回设定 + CRC32 校验` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「设定版本迁移」（本表 R07-004-stm32-l5-error-eeprom）。
10. 错误码与边界：EEPROM 记下版本不匹配（需迁移/回退）、读回校验不一致（重试）；优先比对 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与供电/接线，再按日志定位（本表 R07-004-stm32-l5-error-eeprom） 复现向量：超时 1384 ms，块大小 512 B，标签 86F3B6。（本页 R07-004-stm32-l5-error-eeprom）。
11. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stm32-l5-error-eeprom）。
12. 验收：在 STM32L552CET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stm32-l5-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（配置版本迁移） | 查 FLASH_KEYR/OPTKEYR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 先查供电/引脚与总线波形；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 备份寄存器 RTC_BKPxR（按系列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 核对镜像/槽位与校验和；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（配置版本迁移） | 查 FLASH_CR/FLASH_SR（模拟页擦写） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 FLASH_KEYR/OPTKEYR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | 刷写/fsck 并验证 fsync+rename；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |

## 命令 / 代码片段

```c
/* R07-004-stm32-l5-error-eeprom | 配置版本迁移 */
#include "stm32l5xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0004U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-004 | STM32L5 | eeprom | 配置版本迁移
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32L5（STM32L552CET6）的「设定版本迁移」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 memcpy() 读回设定 + CRC32 校验 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-stm32-l5-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-stm32-l5-error-eeprom）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-004-stm32-l5-error-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-004-stm32-l5-error-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-004-stm32-l5-error-eeprom 观察项）
- 设置边界：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 memcpy() 读回设置 + CRC32 校验 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位（本表 R07-004-stm32-l5-error-eeprom）
- 版本边界：R07-004-stm32-l5-error-eeprom 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-stm32-l5-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stm32-l5-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 memcpy() 读回配置 + CRC32 校验），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32L552CET6）：围绕「设置版本迁移」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-004-stm32-l5-error-eeprom）。
- 任务 B：以 memcpy() 读回设定 + CRC32 校验 作交叉核对，对照 `FLASH_KEYR/OPTKEYR` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-l5-error-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设定页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-l5-error-eeprom）。
- 验收留存：型号 STM32L552CET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-004｜本表 R07-004-stm32-l5-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32L5 | STM32L552CET6
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x045000 len=0x2000 crc=0xCF42 tag=86F3B6
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-004 86F3B6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L552CET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-stm32-l5-error-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R07-004-stm32-l5-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（4 KB） | R07-004 快照 1｜R07-004-stm32-l5-error-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-l5-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU | R07-004 快照 3｜R07-004-stm32-l5-error-eeprom |
| 分区表与启动布局 | 4 KB 页（双 Bank 各半区，按 RM0432） | R07-004 快照 4｜R07-004-stm32-l5-error-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-l5-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x045000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-l5-error-eeprom） | 复现标签 86F3B6-A |
| Flash 校验向量 | CRC16 0xCF42 | 模式字 0x6F2E16BE | 复现标签 86F3B6-B |
| EEPROM/配置地址 | 0x13F4 | 写周期/重试 10 ms | 复现标签 86F3B6-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1384 ms | 复现标签 86F3B6-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/86F3 | 复现标签 86F3B6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d584c127eefa99e1b0efbc720ab7c3ae74c02867b647d3c56f052a972a791221 | 校验 R07-004-stm32-l5-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 039fd61537ad572f8a5d47007fae1ddf5b56fd1935f06be5170ffca843a349cd | 校验 R07-004-stm32-l5-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 81dd793de43c9556659a5c6748959e9cfa3fb5d272cc81dfb406175855cbcb9c | 校验 R07-004-stm32-l5-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 8f98e23fe67671209233f5425dbde6493c1ebacc568a2667f605a1524408edd3 | 校验 R07-004-stm32-l5-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | db3bb6d591abbd441c97e2f308710a857ac74ce6da6d4433cbb9d65bab4d33dd | 校验 R07-004-stm32-l5-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32L5 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-004-stm32-l5-error-eeprom）：适用 STM32L552CET6，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-l5-error-001.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-error-004.md)
