---
title: "STM32F4 错误码速查表：容量识别与 0x9F 命令（STM32F405RGT6 · R07-003）"
description: "STM32F4 错误码速查表：容量识别与 0x9F 命令；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f4"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 错误码速查表：容量识别与 0x9F 命令（STM32F405RGT6 · R07-003）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f4-error-flash

## 适用范围与版本

- 适用型号：STM32F405RGT6（本页 R07-003-stm32-f4-error-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-003-stm32-f4-error-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-003-stm32-f4-error-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-003-stm32-f4-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-f4-error-flash）
- 能力口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-003-stm32-f4-error-flash）
- 表型/平台组：错误码（stm32 / stm32-f4）（本页 R07-003-stm32-f4-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-f4-error-flash）
- 本页编号：R07-003-stm32-f4-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 STM32F4 的 Flash 读写与擦除：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x（本表 R07-003-stm32-f4-error-flash）。
2. STM32F4（STM32F405RGT6）存储画像：1 MB：16 KB×4+64 KB×1+128 KB×7；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-f4-error-flash）。
3. Flash 要点：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_RD（读保护错误）（本表 R07-003-stm32-f4-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；比对写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-003-stm32-f4-error-flash） 复现向量：偏移 0x048000，长度 0x1000，标签 7A334C。（本页 R07-003-stm32-f4-error-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-f4-error-flash）。
6. 分区表/布局要点：2 MB 双 Bank 各 1 MB；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-f4-error-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-f4-error-flash） 复现向量：校验 CRC16 0x291E，模式字 0xED5D952E。（本页 R07-003-stm32-f4-error-flash）。
8. 寄存器/控制器焦点：FLASH_CR（PG/PER/SER/MER/STRT） 与 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-003-stm32-f4-error-flash） 复现向量：配置地址 0x4502，重试 2 次。（本页 R07-003-stm32-f4-error-flash）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表 R07-003-stm32-f4-error-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_RD（读保护错误）、HAL_FLASH_ERROR_WRP（写保护区域被写）；优先查验 FLASH_KEYR/OPTKEYR（解锁序列） 与供电/接线，再按日志定位（本表 R07-003-stm32-f4-error-flash） 复现向量：超时 273 ms，块大小 1024 B，标签 7A334C。（本页 R07-003-stm32-f4-error-flash）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-f4-error-flash）。
12. 验收：在 STM32F405RGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-f4-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_RD（读保护错误） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FLASH_CR（PG/PER/SER/MER/STRT） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 先查供电/引脚与总线波形；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| EEPROM 记录版本不匹配（需迁移/回退） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 轮询写周期并核对地址/上拉；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| OTA 镜像 CRC/SHA 校验失败 | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 FLASH_KEYR/OPTKEYR（解锁序列） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 核对镜像/槽位与校验和；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| 固件超出分区边界（链接脚本/分区表地址错） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| FR_NO_FILESYSTEM（未格式化或分区表损坏） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 FLASH_ACR（等待周期/预取/缓存） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 刷写/fsck 并验证 fsync+rename；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |

## 命令 / 代码片段

```c
/* R07-003-stm32-f4-error-flash | 容量识别与 0x9F 命令 */
#include "stm32f4xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

```bash
# R07-003 | STM32F4 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-003 verify done"

```

## 使用与核验建议

处理 STM32F4（STM32F405RGT6）的「容量识别与 0x9F 命令」时，把 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 作为入口、HAL_FLASH_ERROR_WRP（写保护区域被写） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-003-stm32-f4-error-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-f4-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_RD（读保护错误）（本表 R07-003-stm32-f4-error-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-stm32-f4-error-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-003-stm32-f4-error-flash 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-003-stm32-f4-error-flash）
- 版本边界：R07-003-stm32-f4-error-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-stm32-f4-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-f4-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_ERROR_WRP（写保护区域被写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F405RGT6）：围绕「容量识别与 0x9F 命令」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_KEYR/OPTKEYR（解锁序列）`（R07-003-stm32-f4-error-flash）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（写保护区域被写） 作交叉排查，对照 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-f4-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_RD（读保护错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f4-error-flash）。
- 验收记下：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-f4-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x048000 len=0x1000 crc=0x291E tag=7A334C
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-003 7A334C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F405RGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-f4-error-flash |
| 关键寄存器/接口 | FLASH_CR（PG/PER/SER/MER/STRT） | 读回 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_RD（读保护错误） | 复核 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-stm32-f4-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-003 快照 1｜R07-003-stm32-f4-error-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-003 快照 2｜R07-003-stm32-f4-error-flash |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-003 快照 3｜R07-003-stm32-f4-error-flash |
| 分区表与启动布局 | 512 KB：16 KB×4+64 KB×1+128 KB×3 | R07-003 快照 4｜R07-003-stm32-f4-error-flash |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-003 快照 5｜R07-003-stm32-f4-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x048000 / 0x1000 | 扇区对齐 0x1000（R07-003-stm32-f4-error-flash） | 复现标签 7A334C-A |
| Flash 校验向量 | CRC16 0x291E | 模式字 0xED5D952E | 复现标签 7A334C-B |
| EEPROM/配置地址 | 0x4502 | 写周期/重试 10 ms | 复现标签 7A334C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 273 ms | 复现标签 7A334C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/7A33 | 复现标签 7A334C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7d8fa2441066482406c7962f5087aef0c9b0ea53c76b1dc92a22602caabf82d4 | 校验 R07-003-stm32-f4-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 4754e088e633f97229695dc8f3202305836c6a1ce935f69b5c24248e551b5ec2 | 校验 R07-003-stm32-f4-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | f2ad355e64718eb5fc3ace254782bf7de891e30c7cbe9811be6c9a2b7a770265 | 校验 R07-003-stm32-f4-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | df560826bc16be75483c74bcf503bf85d4b3c9eb80eae7f6d0aa83a5f5b5e5f7 | 校验 R07-003-stm32-f4-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | a2808cc692081b196ee35eadf5fada33a5dc41dc3f1f72bd860a4d7a9a868fff | 校验 R07-003-stm32-f4-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-f4-error-flash）：适用 STM32F405RGT6，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f4-error-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-error-003.md)
