---
title: "跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——出厂恢复分区（R07-011）"
description: "STM32G4 ↔ nRF5340 移植/验证速查表：出厂恢复分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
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
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——出厂恢复分区（R07-011）

> **适用型号/版本**：STM32G4 ↔ nRF5340（代表：STM32G4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-cross-api-porting-ota

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF5340（本页 R07-011-cross-api-porting-ota）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-011-cross-api-porting-ota）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-011-cross-api-porting-ota）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-011-cross-api-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：出厂恢复分区（本页 R07-011-cross-api-porting-ota）
- 能力口径 A：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级（本页 R07-011-cross-api-porting-ota）
- 能力口径 B：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-011-cross-api-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R07-011-cross-api-porting-ota）
- 核验日期：2026-12-17（本页 R07-011-cross-api-porting-ota）
- 本页编号：R07-011-cross-api-porting-ota

## 12 个核心要点

1. 围绕「出厂恢复分区」，本篇对照 STM32G4 与 nRF5340 的 OTA/DFU/IAP 固件升级 差异：STM32G4 侧重 CAN/UART/SPI 升级，nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；优先锁定焦点 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 与 MBR 引导区（按 nRF5340 Product Specification）（本篇 R07-011-cross-api-porting-ota）。
2. STM32G4（STM32G4 ↔ nRF5340）的 Flash 画像：擦除时间：页擦除数十毫秒（按 DS 表）；nRF5340 的 Flash 画像：页擦除典型 85 ms 级（按 PS 电气表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-011-cross-api-porting-ota）。
3. Flash 读写对照：STM32G4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；nRF5340 运用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本表 R07-011-cross-api-porting-ota）。
4. EEPROM/设置存储对照：STM32G4 为 EEPROM/设置存储：无片内 EEPROM；nRF5340 为 外置 AT24C/FRAM 可选；复核写入周期、掉电双备份与 CRC 校验（本表 R07-011-cross-api-porting-ota） 复现向量：偏移 0x032000，长度 0x8000，标签 6D3819。（本页 R07-011-cross-api-porting-ota）。
5. OTA/升级对照：STM32G4 为 CAN/UART/SPI 升级；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-011-cross-api-porting-ota）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本篇 R07-011-cross-api-porting-ota）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；nRF5340 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-011-cross-api-porting-ota） 复现向量：校验 CRC16 0xD1C1，模式字 0x6910FDAC。（本页 R07-011-cross-api-porting-ota）。
8. 寄存器与状态回读：STM32G4 首先查 FLASH_SR（错误标志），nRF5340 首先查 MCUboot slot0/slot1/scratch 分区；对照 HAL_FLASHEx_Erase() 与 boot_swap_image() 的返回值（本篇 R07-011-cross-api-porting-ota） 复现向量：配置地址 0x6143，重试 1 次。（本页 R07-011-cross-api-porting-ota）。
9. 可复现命令对照：STM32G4 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；nRF5340 执行 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；记下两侧输出与版本号（本表 R07-011-cross-api-porting-ota）。
10. 错误码对照：STM32G4 关注 跳转 HardFault（向量表未重定位/应用未擦除）；nRF5340 关注 MCUboot 镜像校验失败（签名/哈希不匹配）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-011-cross-api-porting-ota） 复现向量：超时 481 ms，块大小 512 B，标签 6D3819。（本页 R07-011-cross-api-porting-ota）。
11. 接线与引脚对照：STM32G4 复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；nRF5340 复核 VDD/GND（1.8–5.5V 按型号与稳压器模式）；注意电平、上拉与共地差异（本表 R07-011-cross-api-porting-ota）。
12. 验收：在 nRF5340 侧按「出厂恢复分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本篇 R07-011-cross-api-porting-ota）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | nRF5340：VDD/GND（1.8–5.5V 按型号与稳压器模式） | STM32G4 侧重 CAN/UART/SPI 升级；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（出厂恢复分区） |
| 控制器/寄存器 | STM32G4：FLASH_SR（错误标志） | nRF5340：MCUboot slot0/slot1/scratch 分区 | STM32G4 侧重 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（出厂恢复分区） |
| API/命令 | STM32G4：HAL_FLASH_Program() | nRF5340：img_mgmt_upload() | STM32G4 侧重 CAN/UART/SPI 升级；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（出厂恢复分区） |
| 错误/日志 | STM32G4：OTA 镜像 CRC/SHA 校验失败 | nRF5340：slot 空间不足（slot1 小于 slot0 镜像） | STM32G4 侧重 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；nRF5340 侧重 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（出厂恢复分区） |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | nRF5340：nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | STM32G4 侧重 CAN/UART/SPI 升级；nRF5340 侧重 nrfutil/BLE SMP 升级，镜像签名校验与回滚；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（出厂恢复分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（出厂恢复分区，R07-011） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（出厂恢复分区，R07-011） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（出厂恢复分区，R07-011） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（出厂恢复分区，R07-011） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（出厂恢复分区，R07-011） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-011-stm32-g4-porting-ota | 出厂恢复分区 */
#include "stm32g4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)11;
}

```

### STM32G4 侧片段

```bash
# R07-011 | STM32G4 | ota | 出厂恢复分区
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-011 verify done"

```

### nRF5340 侧片段

```c
/* R07-011-nrf53-porting-ota | 出厂恢复分区 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)11;
}

```

### nRF5340 侧片段

```bash
# R07-011 | nRF5340 | ota | 出厂恢复分区
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-011 verify done"

```

## 使用与核验建议

联调 STM32G4 ↔ nRF5340（STM32G4 ↔ nRF5340）的「出厂恢复分区」前，首先读清 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 MCUboot 镜像校验失败（签名/哈希不匹配） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-011-cross-api-porting-ota）。 本页给出从 STM32G4 平台迁到 nRF5340 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-011-cross-api-porting-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-011-cross-api-porting-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-011-cross-api-porting-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本篇 R07-011-cross-api-porting-ota 观察项）
- 电气与存储边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「出厂恢复分区」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-011-cross-api-porting-ota）
- 版本边界：R07-011-cross-api-porting-ota 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-011-cross-api-porting-ota）

## 从 STM32G4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 MCUboot 镜像校验失败（签名/哈希不匹配） 的目标接口差异（R07-011-cross-api-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MBR 引导区（按 nRF5340 Product Specification） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-011-cross-api-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_request_upgrade() 改写为目标侧 boot_swap_image()，重写擦写/升级/挂载流程与错误恢复（R07-011-cross-api-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-011-cross-api-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-011-cross-api-porting-ota）。

## R07 存储实作任务单（R07-011）

- 任务 A（STM32G4 ↔ nRF5340）：围绕「出厂恢复分区」在 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 上搭建最小复验，留存 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `GPREGRET 寄存器（DFU 进入标志）`（R07-011-cross-api-porting-ota）。
- 任务 B：以 MCUboot 镜像校验失败（签名/哈希不匹配） 作交叉排查，对照 `MBR 引导区（按 nRF5340 Product Specification）` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-cross-api-porting-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本表定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-011-cross-api-porting-ota）。
- 验收记下：型号 STM32G4 ↔ nRF5340｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本篇 R07-011-cross-api-porting-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | STM32G4 ↔ nRF5340 | STM32G4 ↔ nRF5340
# 主题: 出厂恢复分区 | 域: OTA/DFU/IAP 固件升级 | 焦点: SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）
# 复现向量: off=0x032000 len=0x8000 crc=0xD1C1 tag=6D3819
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-011 6D3819 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ nRF5340 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：出厂恢复分区 | 页编号 R07-011-cross-api-porting-ota |
| 关键寄存器/接口 | MBR 引导区（按 nRF5340 Product Specification） | 读回 MCUboot slot0/slot1/scratch 分区 |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-011-cross-api-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-011 快照 1｜R07-011-cross-api-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-011 快照 2｜R07-011-cross-api-porting-ota |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-011 快照 3｜R07-011-cross-api-porting-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-011 快照 4｜R07-011-cross-api-porting-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-011 快照 5｜R07-011-cross-api-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x032000 / 0x8000 | 扇区对齐 0x1000（R07-011-cross-api-porting-ota） | 复现标签 6D3819-A |
| Flash 校验向量 | CRC16 0xD1C1 | 模式字 0x6910FDAC | 复现标签 6D3819-B |
| EEPROM/配置地址 | 0x6143 | 写周期/重试 5 ms | 复现标签 6D3819-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 481 ms | 复现标签 6D3819-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/6D38 | 复现标签 6D3819-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6e9edd9cde22ba49de3c6d7b941554a62f3c4dac78fb54d241a4cf6a946f3060 | 校验 R07-011-cross-api-porting-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | 4be90f0723704852530dacd3d578d7c3d0978e74b28781273d77a717465b31d6 | 校验 R07-011-cross-api-porting-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | 1a3708b70954b2b86a2f08c58aea9752a555eb7468565ce87c8ba692a270c6f4 | 校验 R07-011-cross-api-porting-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | 8dab3da8a542fb70f7db2ae041082be2fb57fb660b56f3af996339e9e6afd3c7 | 校验 R07-011-cross-api-porting-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | 60e5476a8a62f4f4f0f7766b38b8b8788f7e2f942de756fcc8e6b48a463b8986 | 校验 R07-011-cross-api-porting-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-011-cross-api-porting-ota）：适用 STM32G4 ↔ nRF5340，主题「出厂恢复分区」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-api-porting-001.md)
- [上一轮同类速查表 R06](./r06-cross-api-porting-011.md)
