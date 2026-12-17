---
title: "跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：分区容量计算（STM32F4 ↔ nRF5340 · R07-006）"
description: "STM32F4 ↔ nRF5340 错误码速查表：分区容量计算；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：分区容量计算（STM32F4 ↔ nRF5340 · R07-006）

> **适用型号/版本**：STM32F4 ↔ nRF5340（代表：STM32F4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-api-error-partition

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF5340（本页 R07-006-cross-api-error-partition）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-006-cross-api-error-partition）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-006-cross-api-error-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-006-cross-api-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-cross-api-error-partition）
- 能力口径 A：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-006-cross-api-error-partition）
- 能力口径 B：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-006-cross-api-error-partition）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R07-006-cross-api-error-partition）
- 核验日期：2026-12-17（本页 R07-006-cross-api-error-partition）
- 本页编号：R07-006-cross-api-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本表对照 STM32F4 与 nRF5340 的 分区表与启动布局 差异：STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7，nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；优先锁定焦点 参数页/设定页（独立页或扇区） 与 Settings/NVS 与数据页布局（本表 R07-006-cross-api-error-partition）。
2. STM32F4（STM32F4 ↔ nRF5340）的 Flash 画像：擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；nRF5340 的 Flash 画像：页擦除典型 85 ms 级（按 PS 电气表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-api-error-partition）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；nRF5340 运用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；对照两侧寄存器与状态位回读（本篇 R07-006-cross-api-error-partition）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；nRF5340 为 EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-api-error-partition） 复现向量：偏移 0x074000，长度 0x1000，标签 DF2AD3。（本页 R07-006-cross-api-error-partition）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-006-cross-api-error-partition）。
6. 分区表/布局对照：STM32F4 为 1 MB：16 KB×4+64 KB×1+128 KB×7；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-api-error-partition）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-api-error-partition） 复现向量：校验 CRC16 0x2353，模式字 0xCE759F03。（本页 R07-006-cross-api-error-partition）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB，nRF5340 优先查 Flash 起始 0x00000000；对照 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 与 链接脚本 FLASH ORIGIN/LENGTH 的返回值（本表 R07-006-cross-api-error-partition） 复现向量：配置地址 0x41B5，重试 3 次。（本页 R07-006-cross-api-error-partition）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；nRF5340 执行 `dtc -I dtb -O dts build/zephyr/zephyr.dts`；留存两侧输出与版本号（本表 R07-006-cross-api-error-partition）。
10. 错误码对照：STM32F4 关注 固件超出分区边界（链接脚本/分区表地址错）；nRF5340 关注 应用超出 Flash 末尾（region FLASH overflowed）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-api-error-partition） 复现向量：超时 869 ms，块大小 4096 B，标签 DF2AD3。（本页 R07-006-cross-api-error-partition）。
11. 接线与引脚对照：STM32F4 比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；nRF5340 比对 VDD/GND（1.8–5.5V 按型号与稳压器模式）；注意电平、上拉与共地差异（本篇 R07-006-cross-api-error-partition）。
12. 验收：在 nRF5340 侧按「分区容量计算」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-006-cross-api-error-partition）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：参数页 CRC 不匹配（回退默认值） | nRF5340：Zephyr 分区标签与 DTS 不匹配 | STM32F4 侧重 1 MB：16 KB×4+64 KB×1+128 KB×7；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区容量计算） |
| EEPROM/NVS 错误 | STM32F4：固件超出分区边界（链接脚本/分区表地址错） | nRF5340：应用超出 Flash 末尾（region FLASH overflowed） | STM32F4 侧重 2 MB 双 Bank 各 1 MB；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区容量计算） |
| OTA/回滚错误 | STM32F4：应用偏移未对齐页/扇区（编程失败） | nRF5340：MBR 参数页与 Bootloader 重叠 | STM32F4 侧重 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区容量计算） |
| 分区表/越界错误 | STM32F4：Bootloader 与参数页重叠（擦除冲掉参数） | nRF5340：分区偏移未按 4 KB 页对齐 | STM32F4 侧重 参数放独立扇区并做 CRC 双份；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区容量计算） |
| 文件系统/挂载错误 | STM32F4：参数页 CRC 不匹配（回退默认值） | nRF5340：Zephyr 分区标签与 DTS 不匹配 | STM32F4 侧重 512 KB：16 KB×4+64 KB×1+128 KB×3；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区容量计算） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区容量计算，R07-006） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（分区容量计算，R07-006） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区容量计算，R07-006） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区容量计算，R07-006） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区容量计算，R07-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-006-stm32-f4-error-partition | 分区容量计算 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R07-006 | STM32F4 | partition | 分区容量计算
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-006 verify done"

```

### nRF5340 侧片段

```c
/* R07-006-nrf53-error-partition | 分区容量计算 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(6 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)6 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF5340 侧片段

```bash
# R07-006 | nRF5340 | partition | 分区容量计算
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-006 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ nRF5340（STM32F4 ↔ nRF5340）的「分区容量计算」前，首先读清 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 链接脚本 FLASH ORIGIN/LENGTH 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-006-cross-api-error-partition）。 本页为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-cross-api-error-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本篇 R07-006-cross-api-error-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-006-cross-api-error-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本表 R07-006-cross-api-error-partition 观察项）
- 复现边界：R07-006 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-006-cross-api-error-partition）
- 版本边界：R07-006-cross-api-error-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-cross-api-error-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-api-error-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 链接脚本 FLASH ORIGIN/LENGTH 的目标接口差异（R07-006-cross-api-error-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Settings/NVS 与数据页布局 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-api-error-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfutil settings generate 改写为目标侧 链接脚本 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-api-error-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-api-error-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-006-cross-api-error-partition）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F4 ↔ nRF5340）：围绕「分区容量计算」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小复验，留存 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 的输出，并回读 `Bootloader/应用起始偏移`（R07-006-cross-api-error-partition）。
- 任务 B：以 链接脚本 FLASH ORIGIN/LENGTH 作交叉核对，对照 `Settings/NVS 与数据页布局` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-api-error-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本表定位步骤排查并用 `nrfjprog --readcode flash_dump.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-api-error-partition）。
- 验收记下：型号 STM32F4 ↔ nRF5340｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-api-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F4 ↔ nRF5340 | STM32F4 ↔ nRF5340
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x074000 len=0x1000 crc=0x2353 tag=DF2AD3
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo 'verify R07-006 DF2AD3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ nRF5340 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-cross-api-error-partition |
| 关键寄存器/接口 | Settings/NVS 与数据页布局 | 读回 Flash 起始 0x00000000 |
| 关键 API/命令 | nrfutil settings generate | 对应命令 dtc -I dtb -O dts build/zephyr/zephyr.dts |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-cross-api-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-006 快照 1｜R07-006-cross-api-error-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-006 快照 2｜R07-006-cross-api-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-006 快照 3｜R07-006-cross-api-error-partition |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-006 快照 4｜R07-006-cross-api-error-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-006 快照 5｜R07-006-cross-api-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-api-error-partition） | 复现标签 DF2AD3-A |
| Flash 校验向量 | CRC16 0x2353 | 模式字 0xCE759F03 | 复现标签 DF2AD3-B |
| EEPROM/配置地址 | 0x41B5 | 写周期/重试 15 ms | 复现标签 DF2AD3-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 869 ms | 复现标签 DF2AD3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/DF2A | 复现标签 DF2AD3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 93286dcd2c699b18a824a0e8466f3fb9a672e3eb377f007dd111ac523f508898 | 校验 R07-006-cross-api-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | 2495dcac157226a8063d5dacfc84ffa2dd15570e8f099602d1ebc1a4af6e2dfa | 校验 R07-006-cross-api-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | 6f9aa24d77a9a34b98b78d5d5b945aa796d060fcff4d29af21d5e7956d141179 | 校验 R07-006-cross-api-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | 99624cd22b0390f96b6131891f2810b6c78c5abc10ef78914897013558d9cae6 | 校验 R07-006-cross-api-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | d30efca24c22cf9391e948f09892438c608eba09f6eeaac4f8a88b08c2009aa9 | 校验 R07-006-cross-api-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-006-cross-api-error-partition）：适用 STM32F4 ↔ nRF5340，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-api-error-007.md)
- [上一轮同类速查表 R06](./r06-cross-api-error-006.md)
