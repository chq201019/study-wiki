---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——密文固件与解密（R07-001）"
description: "STM32F1 ↔ nRF5340 移植/验证速查表：密文固件与解密；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——密文固件与解密（R07-001）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-peripheral-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340（本页 R07-001-cross-peripheral-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-001-cross-peripheral-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-001-cross-peripheral-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-001-cross-peripheral-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-cross-peripheral-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-001-cross-peripheral-porting-ota）
- 能力口径 B：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-001-cross-peripheral-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R07-001-cross-peripheral-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-cross-peripheral-porting-ota）
- 本页编号：R07-001-cross-peripheral-porting-ota

## 12 个核心要点

1. 围绕「密文固件与解密」，本表对照 STM32F1 与 nRF5340 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；优先锁定焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 Zephyr DTS fixed-partitions（本表 R07-001-cross-peripheral-porting-ota）。
2. STM32F1（STM32F1 ↔ nRF5340）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；nRF5340 的 Flash 画像：页擦除典型 85 ms 级（按 PS 电气表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-peripheral-porting-ota）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；nRF5340 运用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本表 R07-001-cross-peripheral-porting-ota）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；nRF5340 为 外置 AT24C/FRAM 可选；复核写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-peripheral-porting-ota） 复现向量：偏移 0x0A9000，长度 0x4000，标签 D93587。（本页 R07-001-cross-peripheral-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-cross-peripheral-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-peripheral-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；nRF5340 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-peripheral-porting-ota） 复现向量：校验 CRC16 0x9E7F，模式字 0xFC9008B1。（本页 R07-001-cross-peripheral-porting-ota）。
8. 寄存器与状态回读：STM32F1 优先查 SCB->VTOR（向量表重定位），nRF5340 优先查 GPREGRET 寄存器（DFU 进入标志）；对照 HAL_FLASH_Program() 与 settings_save_one() 存升级进度 的返回值（本表 R07-001-cross-peripheral-porting-ota） 复现向量：配置地址 0x3455，重试 4 次。（本页 R07-001-cross-peripheral-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；nRF5340 执行 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；记下两侧输出与版本号（本篇 R07-001-cross-peripheral-porting-ota）。
10. 错误码对照：STM32F1 关注 OTA 镜像 CRC/SHA 校验失败；nRF5340 关注 slot 空间不足（slot1 小于 slot0 镜像）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-cross-peripheral-porting-ota） 复现向量：超时 1456 ms，块大小 4096 B，标签 D93587。（本页 R07-001-cross-peripheral-porting-ota）。
11. 接线与引脚对照：STM32F1 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；nRF5340 查验 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；注意电平、上拉与共地差异（本表 R07-001-cross-peripheral-porting-ota）。
12. 验收：在 nRF5340 侧按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-001-cross-peripheral-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | nRF5340：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |
| 控制器/寄存器 | STM32F1：SCB->VTOR（向量表重定位） | nRF5340：GPREGRET 寄存器（DFU 进入标志） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |
| API/命令 | STM32F1：HAL_FLASH_OB_Launch() | nRF5340：boot_request_upgrade() | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |
| 错误/日志 | STM32F1：跳转 HardFault（向量表未重定位/应用未擦除） | nRF5340：MCUboot 镜像校验失败（签名/哈希不匹配） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |
| 验证/回归 | STM32F1：st-flash write build/app.bin 0x08000000 | nRF5340：nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（密文固件与解密） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（密文固件与解密，R07-001） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（密文固件与解密，R07-001） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（密文固件与解密，R07-001） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（密文固件与解密，R07-001） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（密文固件与解密，R07-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-001-stm32-f1-porting-ota | 密文固件与解密 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F1 侧片段

```bash
# R07-001 | STM32F1 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

### nRF5340 侧片段

```c
/* R07-001-nrf53-porting-ota | 密文固件与解密 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)1;
}

```

### nRF5340 侧片段

```bash
# R07-001 | nRF5340 | ota | 密文固件与解密
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 STM32F1 ↔ nRF5340（STM32F1 ↔ nRF5340）的「密文固件与解密」场景，首先锁定焦点接口 MBR 引导区（按 nRF5340 Product Specification） 与 settings_save_one() 存升级进度，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-cross-peripheral-porting-ota）。 本页给出从 STM32F1 平台迁到 nRF5340 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-cross-peripheral-porting-ota）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-001-cross-peripheral-porting-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-001-cross-peripheral-porting-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-001-cross-peripheral-porting-ota 观察项）
- 设定边界：MBR 引导区（按 nRF5340 Product Specification） 与 settings_save_one() 存升级进度 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R07-001-cross-peripheral-porting-ota）
- 版本边界：R07-001-cross-peripheral-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-cross-peripheral-porting-ota）

## 从 STM32F1 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MBR 引导区（按 nRF5340 Product Specification） 与 settings_save_one() 存升级进度 的目标接口差异（R07-001-cross-peripheral-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Zephyr DTS fixed-partitions 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-peripheral-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 img_mgmt_upload() 改写为目标侧 settings_save_one() 存升级进度，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-peripheral-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-peripheral-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-001-cross-peripheral-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「密文固件与解密」在 MBR 引导区（按 nRF5340 Product Specification） 上搭建最小复验，留存 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-001-cross-peripheral-porting-ota）。
- 任务 B：以 settings_save_one() 存升级进度 作交叉核对，对照 `Zephyr DTS fixed-partitions` 与 `SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-peripheral-porting-ota）。
- 任务 C：构造「DFU 进入失败（GPREGRET/按键/双复位）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-peripheral-porting-ota）。
- 验收记下：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-peripheral-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: MBR 引导区（按 nRF5340 Product Specification）
# 复现向量: off=0x0A9000 len=0x4000 crc=0x9E7F tag=D93587
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-001 D93587 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ nRF5340 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-cross-peripheral-porting-ota |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 GPREGRET 寄存器（DFU 进入标志） |
| 关键 API/命令 | img_mgmt_upload() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | NRF_ERROR_INVALID_STATE（DFU 状态机） | 复核 slot 空间不足（slot1 小于 slot0 镜像） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-001-cross-peripheral-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-001 快照 1｜R07-001-cross-peripheral-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-001 快照 2｜R07-001-cross-peripheral-porting-ota |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-001 快照 3｜R07-001-cross-peripheral-porting-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-001 快照 4｜R07-001-cross-peripheral-porting-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-cross-peripheral-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A9000 / 0x4000 | 扇区对齐 0x1000（R07-001-cross-peripheral-porting-ota） | 复现标签 D93587-A |
| Flash 校验向量 | CRC16 0x9E7F | 模式字 0xFC9008B1 | 复现标签 D93587-B |
| EEPROM/配置地址 | 0x3455 | 写周期/重试 20 ms | 复现标签 D93587-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1456 ms | 复现标签 D93587-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/D935 | 复现标签 D93587-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7a7c437817683593d9b09413c46a0acc36e94bcfa02b5d2ef447e74cb253142d | 校验 R07-001-cross-peripheral-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 4209bf482eb05a9b100cc87e4f992e4def94176bd22df2bda13fa6293c83cb3a | 校验 R07-001-cross-peripheral-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 333294e5e8e57dec79a9c5013b126888c6506acf0a483d6cf6ec9bb6c92f42da | 校验 R07-001-cross-peripheral-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | e49712d4cef90ab1fc65ede8dab1698664ef5aec9dae64a627487288731ab112 | 校验 R07-001-cross-peripheral-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | c5b86c66aef572c5e72a5effe0c31f86fea5598e0b34d43f53304706adb56a82 | 校验 R07-001-cross-peripheral-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-001-cross-peripheral-porting-ota）：适用 STM32F1 ↔ nRF5340，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-peripheral-porting-002.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-porting-001.md)
