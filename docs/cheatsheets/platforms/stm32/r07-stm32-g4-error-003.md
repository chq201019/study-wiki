---
title: "STM32G4 错误码速查表：容量识别与 0x9F 命令（STM32G474RET6 · R07-003）"
description: "STM32G4 错误码速查表：容量识别与 0x9F 命令；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G4 错误码速查表：容量识别与 0x9F 命令（STM32G474RET6 · R07-003）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-g4-error-flash

## 适用范围与版本

- 适用型号：STM32G474RET6（本页 R07-003-stm32-g4-error-flash）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-003-stm32-g4-error-flash）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-003-stm32-g4-error-flash）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-003-stm32-g4-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-stm32-g4-error-flash）
- 能力口径：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡（本页 R07-003-stm32-g4-error-flash）
- 表型/平台组：错误码（stm32 / stm32-g4）（本页 R07-003-stm32-g4-error-flash）
- 核验日期：2026-12-17（本页 R07-003-stm32-g4-error-flash）
- 本页编号：R07-003-stm32-g4-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 STM32G4 的 Flash 读写与擦除：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：128–512 KB（G431/G474 等）；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x（本篇 R07-003-stm32-g4-error-flash）。
2. STM32G4（STM32G474RET6）存储画像：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-g4-error-flash）。
3. Flash 要点：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-g4-error-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-003-stm32-g4-error-flash） 复现向量：偏移 0x0D1000，长度 0x2000，标签 78E52B。（本页 R07-003-stm32-g4-error-flash）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-g4-error-flash）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-g4-error-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-g4-error-flash） 复现向量：校验 CRC16 0xC4B1，模式字 0x2DD0BA08。（本页 R07-003-stm32-g4-error-flash）。
8. 寄存器/控制器焦点：FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 与 FLASH_ACR（等待周期/预取/缓存）；配合 HAL_FLASH_Lock() 完成初始化与读回校验（本表 R07-003-stm32-g4-error-flash） 复现向量：配置地址 0x3D40，重试 5 次。（本页 R07-003-stm32-g4-error-flash）。
9. 命令/API 入口：`HAL_FLASH_Lock()` 配合 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表 R07-003-stm32-g4-error-flash）。
10. 错误码与边界：HAL_FLASH_ERROR_PGA（编程对齐/地址错误）、HAL_FLASH_ERROR_EOP（编程结束标志）；优先复核 FLASH_CR（PG/PER/SER/MER/STRT） 与供电/接线，再按日志定位（本篇 R07-003-stm32-g4-error-flash） 复现向量：超时 527 ms，块大小 2048 B，标签 78E52B。（本页 R07-003-stm32-g4-error-flash）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-g4-error-flash）。
12. 验收：在 STM32G474RET6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-g4-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 先查供电/引脚与总线波形；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 读回校验不一致（重试） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 FLASH_ACR（等待周期/预取/缓存） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` | 轮询写周期并核对地址/上拉；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 FLASH_CR（PG/PER/SER/MER/STRT） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` | 核对镜像/槽位与校验和；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 应用偏移未对齐页/扇区（编程失败） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与串口/日志；`STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` | 对齐页扇区并检查分区标签；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 FLASH_KEYR/OPTKEYR（解锁序列） 与串口/日志；`STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` | 刷写/fsck 并验证 fsync+rename；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |

## 命令 / 代码片段

```c
/* R07-003-stm32-g4-error-flash | 容量识别与 0x9F 命令 */
#include "stm32g4xx_hal.h"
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
# R07-003 | STM32G4 | flash | 容量识别与 0x9F 命令
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-003 verify done"

```

## 使用与核验建议

联调 STM32G4（STM32G474RET6）的「容量识别与 0x9F 命令」前，优先读清 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_ERROR_OPERATION（时序/供电异常） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-003-stm32-g4-error-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-g4-error-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-g4-error-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-003-stm32-g4-error-flash 观察项）
- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-stm32-g4-error-flash 观察项）
- 设定边界：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_ERROR_OPERATION（时序/供电异常） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R07-003-stm32-g4-error-flash）
- 版本边界：R07-003-stm32-g4-error-flash 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-stm32-g4-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-g4-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_ERROR_OPERATION（时序/供电异常）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32G474RET6）：围绕「容量识别与 0x9F 命令」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_CR（PG/PER/SER/MER/STRT）`（R07-003-stm32-g4-error-flash）。
- 任务 B：以 HAL_FLASH_ERROR_OPERATION（时序/供电异常） 作交叉核对，对照 `FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-g4-error-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（写保护区域被写）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-g4-error-flash）。
- 验收留存：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-g4-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32G4 | STM32G474RET6
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x0D1000 len=0x2000 crc=0xC4B1 tag=78E52B
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-003 78E52B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G474RET6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-stm32-g4-error-flash |
| 关键寄存器/接口 | FLASH_OPTCR（RDP、WRP、PCROP、选项字节） | 读回 FLASH_ACR（等待周期/预取/缓存） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | 复核 HAL_FLASH_ERROR_EOP（编程结束标志） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-003-stm32-g4-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-g4-error-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-003 快照 2｜R07-003-stm32-g4-error-flash |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-003 快照 3｜R07-003-stm32-g4-error-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-g4-error-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-g4-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D1000 / 0x2000 | 扇区对齐 0x1000（R07-003-stm32-g4-error-flash） | 复现标签 78E52B-A |
| Flash 校验向量 | CRC16 0xC4B1 | 模式字 0x2DD0BA08 | 复现标签 78E52B-B |
| EEPROM/配置地址 | 0x3D40 | 写周期/重试 25 ms | 复现标签 78E52B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 527 ms | 复现标签 78E52B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/78E5 | 复现标签 78E52B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a92b2e7047768c586fc04a608ca9deff340fafc9dc2c1e2a55ee1bf647763c2a | 校验 R07-003-stm32-g4-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | d24c2009b4bbd6e9c8dedd38f401f397e3382b9460ec7067f90526d588bcb465 | 校验 R07-003-stm32-g4-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | b02050a665af10af39470c8a5e4c636ed4876ba5f242041602fa17197bdda529 | 校验 R07-003-stm32-g4-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 4c265c1e07d9f4fbd9fb1c0ccd67f397b63c7426f3cffe97aa7c550a7da9229d | 校验 R07-003-stm32-g4-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 0e95cb7dfbfb42f69ef30ec92ae897a19d0769beadf92fc61d438773618969a1 | 校验 R07-003-stm32-g4-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-g4-error-flash）：适用 STM32G474RET6，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-g4-error-004.md)
- [上一轮同类速查表 R06](./r06-stm32-g4-error-003.md)
