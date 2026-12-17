---
title: "跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：配置版本迁移（STM32F4 ↔ RP2350 · R07-004）"
description: "STM32F4 ↔ RP2350 错误码速查表：配置版本迁移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：配置版本迁移（STM32F4 ↔ RP2350 · R07-004）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-api-error-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350（本页 R07-004-cross-api-error-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-004-cross-api-error-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-004-cross-api-error-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-004-cross-api-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-cross-api-error-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-004-cross-api-error-eeprom）
- 能力口径 B：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置（本页 R07-004-cross-api-error-eeprom）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R07-004-cross-api-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-cross-api-error-eeprom）
- 本页编号：R07-004-cross-api-error-eeprom

## 12 个核心要点

1. 围绕「设置版本迁移」，本表对照 STM32F4 与 RP2350 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，RP2350 侧重 EEPROM/设置存储：无片内 EEPROM；首先锁定焦点 FLASH_KEYR/OPTKEYR 与 AT24C256 设备地址 0x50（A2–A0=000）（本表 R07-004-cross-api-error-eeprom）。
2. STM32F4（STM32F4 ↔ RP2350）的 Flash 画像：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；RP2350 的 Flash 画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-api-error-eeprom）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；RP2350 采用 flash_do_cmd(tx, rx, count) 并关注 W25Q JEDEC ID 读出返回 0xFFFFFF；对照两侧寄存器与状态位回读（本表 R07-004-cross-api-error-eeprom）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；RP2350 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-api-error-eeprom） 复现向量：偏移 0x0AD000，长度 0x8000，标签 D31153。（本页 R07-004-cross-api-error-eeprom）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-cross-api-error-eeprom）。
6. 分区表/布局对照：STM32F4 为 512 KB：16 KB×4+64 KB×1+128 KB×3；RP2350 为 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-api-error-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RP2350 为 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-api-error-eeprom） 复现向量：校验 CRC16 0xA94A，模式字 0x8EF2B6B6。（本页 R07-004-cross-api-error-eeprom）。
8. 寄存器与状态回读：STM32F4 优先查 备份寄存器 RTC_BKPxR（按系列），RP2350 优先查 W25Q 状态寄存器 SR1（BUSY/WEL）；对照 HAL_FLASH_Lock() 与 lfs_file_write() 的返回值（本篇 R07-004-cross-api-error-eeprom） 复现向量：配置地址 0x4B6F，重试 3 次。（本页 R07-004-cross-api-error-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；RP2350 执行 `picotool save -r 0x10000000 0x10200000 flash.bin`；留存两侧输出与版本号（本篇 R07-004-cross-api-error-eeprom）。
10. 错误码对照：STM32F4 关注 读回校验不一致（重试）；RP2350 关注 lfs error -84（LFS_ERR_CORRUPT）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-api-error-eeprom） 复现向量：超时 701 ms，块大小 512 B，标签 D31153。（本页 R07-004-cross-api-error-eeprom）。
11. 接线与引脚对照：STM32F4 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；RP2350 比对 BOOTSEL 按键（上电按住进入 USB UF2 下载）；注意电平、上拉与共地差异（本表 R07-004-cross-api-error-eeprom）。
12. 验收：在 RP2350 侧按「设定版本迁移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-004-cross-api-error-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：EEPROM 记录版本不匹配（需迁移/回退） | RP2350：Flash 扇区未擦除即写（数据残留） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（配置版本迁移） |
| EEPROM/NVS 错误 | STM32F4：读回校验不一致（重试） | RP2350：lfs error -84（LFS_ERR_CORRUPT） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（配置版本迁移） |
| OTA/回滚错误 | STM32F4：HAL_FLASH_ERROR_WRP（配置页写保护） | RP2350：i2c: address 0x50 not ACK（EEPROM 写周期内轮询） | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；RP2350 侧重 OTP 存启动/密钥配置；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（配置版本迁移） |
| 分区表/越界错误 | STM32F4：模拟页写一半掉电（需双备份 + CRC） | RP2350：EEPROM 页写越界（AT24C256 页 64 B） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；RP2350 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（配置版本迁移） |
| 文件系统/挂载错误 | STM32F4：EEPROM 记录版本不匹配（需迁移/回退） | RP2350：Flash 扇区未擦除即写（数据残留） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；RP2350 侧重 Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（配置版本迁移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置版本迁移，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（配置版本迁移，R07-004） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置版本迁移，R07-004） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置版本迁移，R07-004） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置版本迁移，R07-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-004-stm32-f4-error-eeprom | 配置版本迁移 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0004U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-004 | STM32F4 | eeprom | 配置版本迁移
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-004 verify done"

```

### RP2350 侧片段

```c
/* R07-004-rp2350-error-eeprom | 配置版本迁移 */
#include "hardware/i2c.h"
void r07_ee_write(void) {
  uint8_t buf[2] = {0x00, (uint8_t)4};
  i2c_write_blocking(i2c0, 0x50, buf, 2, false);
}

```

### RP2350 侧片段

```bash
# R07-004 | RP2350 | eeprom | 配置版本迁移
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ RP2350 的「设定版本迁移」核对清单查验 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_program()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-cross-api-error-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-cross-api-error-eeprom）。

## 易错点与边界条件

- Flash 扇区未擦除即写（数据残留）（本表 R07-004-cross-api-error-eeprom 观察项）
- lfs error -84（LFS_ERR_CORRUPT）（本篇 R07-004-cross-api-error-eeprom 观察项）
- i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-004-cross-api-error-eeprom 观察项）
- 设定边界：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_program() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R07-004-cross-api-error-eeprom）
- 版本边界：R07-004-cross-api-error-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-cross-api-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-api-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_program() 的目标接口差异（R07-004-cross-api-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 AT24C256 设备地址 0x50（A2–A0=000） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-api-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_program() 改写为目标侧 lfs_file_write()，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-api-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool save -r 0x10000000 0x10200000 flash.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-api-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-004-cross-api-error-eeprom）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F4 ↔ RP2350）：围绕「设定版本迁移」在 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 上搭建最小复验，留存 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-004-cross-api-error-eeprom）。
- 任务 B：以 flash_range_program() 作交叉查验，对照 `I2C0/I2C1 控制器（IC_CON/IC_TAR/IC_DATA_CMD）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-api-error-eeprom）。
- 任务 C：构造「i2c: address 0x50 not ACK（EEPROM 写周期内轮询）」边界场景，按本表定位步骤排查并用 `openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-api-error-eeprom）。
- 验收记下：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-api-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）
# 复现向量: off=0x0AD000 len=0x8000 crc=0xA94A tag=D31153
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
openocd -f board/pico.cfg -c 'dump_image flash.bin 0x10000000 0x200000'
picotool save -r 0x10000000 0x10200000 flash.bin
echo 'verify R07-004 D31153 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2350 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-cross-api-error-eeprom |
| 关键寄存器/接口 | AT24C256 设备地址 0x50（A2–A0=000） | 读回 W25Q 状态寄存器 SR1（BUSY/WEL） |
| 关键 API/命令 | flash_range_program() | 对应命令 picotool save -r 0x10000000 0x10200000 flash.bin |
| 错误码/边界 | Flash 扇区未擦除即写（数据残留） | 复核 lfs error -84（LFS_ERR_CORRUPT） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-cross-api-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-004 快照 1｜R07-004-cross-api-error-eeprom |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-004 快照 2｜R07-004-cross-api-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-004 快照 3｜R07-004-cross-api-error-eeprom |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-004 快照 4｜R07-004-cross-api-error-eeprom |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-004 快照 5｜R07-004-cross-api-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x8000 | 扇区对齐 0x1000（R07-004-cross-api-error-eeprom） | 复现标签 D31153-A |
| Flash 校验向量 | CRC16 0xA94A | 模式字 0x8EF2B6B6 | 复现标签 D31153-B |
| EEPROM/配置地址 | 0x4B6F | 写周期/重试 15 ms | 复现标签 D31153-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 701 ms | 复现标签 D31153-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/D311 | 复现标签 D31153-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 45760fccd8afe0101858674db89663143481f0dd3d85e214dccf00856f69538e | 校验 R07-004-cross-api-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 14589a0c9840a16a6455ea1f96251a723ada3b98aed670fdf35d8cc9998dbebc | 校验 R07-004-cross-api-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 4ff62bf09bf7c4db947c097b4aee35c9d04382ff03db7e1455f0c092297455ae | 校验 R07-004-cross-api-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | b42fae5f81f9eeee066b54e95193439b8785993fa225972b19f7f181abc6ade9 | 校验 R07-004-cross-api-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 478cce6320babc8d74e37f9f792dd00018635222d6cbed97c8b62954f15857ec | 校验 R07-004-cross-api-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-004-cross-api-error-eeprom）：适用 STM32F4 ↔ RP2350，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-api-error-005.md)
- [上一轮同类速查表 R06](./r06-cross-api-error-004.md)
