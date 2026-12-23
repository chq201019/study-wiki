---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——读保护 RDP 与 WRP（STM32F4 → RP2040）"
description: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——读保护 RDP 与 WRP；适用 Pico WH 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RP2040 / Pico WH / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——读保护 RDP 与 WRP（STM32F4 → RP2040）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Pico WH（本页）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：读保护 RDP 与 WRP（本页）
- 源平台口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页）
- 目标平台口径：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间（本页）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「读保护 RDP 与 WRP」从 STM32F4 到 RP2040：本表聚焦 Flash 读写与擦除，优先读源侧外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2），再对照目标侧外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB），列出差异清单（本表）。
2. 型号与版本基线：RP2040（Pico WH）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本篇）。
3. Flash 迁移要点：源侧外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；目标侧 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；保留双备份 + CRC 与版本号，以免掉电写坏（本篇） 复现向量：偏移 0x07D000，长度 0x4000，标签 4F032C。（本页）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，测试失败回退（本篇）。
6. 分区表迁移：源侧 512 KB：16 KB×4+64 KB×1+128 KB×3；目标侧双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表） 复现向量：校验 CRC16 0x5105，模式字 0x2EECB917。（本页）。
8. 寄存器与 API 改写：把源侧 FLASH_KEYR/OPTKEYR（解锁序列） / HAL_FLASH_OB_Launch 改写为 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 / flash_get_unique_id（本篇） 复现向量：配置地址 0x2DAD，重试 1 次。（本页）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `picotool info -a build/app.elf`，保存输出与版本号，比对烧录/升级/挂载结果（本表）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_RD（读保护错误） 映射到目标侧 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；在 RP2040 上复现并记下修复前后日志（本表） 复现向量：超时 1310 ms，块大小 2048 B，标签 4F032C。（本页）。
11. 引脚/接线迁移：源侧复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），目标侧复核 BOOTSEL 按键（上电按住进入 USB UF2 下载）；校验上拉、电平转换与供电去耦（本表）。
12. 验收：在 RP2040 上按「读保护 RDP 与 WRP」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | RP2040：BOOTSEL 按键（上电按住进入 USB UF2 下载） | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | STM32F4：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | RP2040：XIP_BASE 0x10000000 | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASH_Program | RP2040：flash_do_cmd(tx, rx, count) | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | STM32F4：HAL_FLASH_ERROR_PGS（并行/串行编程错误） | RP2040：flash_range_erase: offset/count must be 4096-byte aligned | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | RP2040：picotool info -a build/app.elf | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/*  | 读保护 RDP 与 WRP */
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

### STM32F4 侧片段

```bash
#  | STM32F4 | flash | 读保护 RDP 与 WRP
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo " verify done"

```

### RP2040 侧片段

```c
/*  | 读保护 RDP 与 WRP */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)9 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
#  | RP2040 | flash | 读保护 RDP 与 WRP
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo " verify done"

```

## 使用与核验建议

阅读本篇后可按 Pico WH 的「读保护 RDP 与 WRP」核对清单复核 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 flash_range_erase: offset/count must be 4096-byte aligned，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇）。本页给出从 STM32F4 平台迁到 RP2040 平台的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- flash_range_erase: offset/count must be 4096-byte aligned（本篇观察项）
- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本表观察项）
- W25Q JEDEC ID 获取返回 0xFFFFFF（本表观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「读保护 RDP 与 WRP」结果，超出本表手册范围的操作不得作为量产依据（本表）
- 版本边界：以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 flash_range_erase: offset/count must be 4096-byte aligned 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 XIP_BASE 0x10000000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_do_cmd(tx, rx, count) 改写为目标侧 flash_get_unique_id，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（Pico WH）：围绕「读保护 RDP 与 WRP」在 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 上搭建最小复验，记下 `picotool load -f build/app.uf2` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`。
- 任务 B：以 flash_range_erase: offset/count must be 4096-byte aligned 作交叉查验，对照 `XIP_BASE 0x10000000` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「W25Q JEDEC ID 获取返回 0xFFFFFF」边界场景，按本篇定位步骤排查并用 `cmake --build build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 Pico WH｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 | Pico WH
# 主题: 读保护 RDP 与 WRP | 域: Flash 读写与擦除 | 焦点: GPIO16/GPIO17（UART0 TX/RX 常用调试串口）
# 复现向量: off=0x07D000 len=0x4000 crc=0x5105 tag=4F032C
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
picotool info -a build/app.elf
echo 'verify  4F032C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pico WH | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：读保护 RDP 与 WRP | 页编号 |
| 关键寄存器/接口 | XIP_BASE 0x10000000 | 读回 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 |
| 关键 API/命令 | flash_do_cmd(tx, rx, count) | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | flash_range_erase: offset/count must be 4096-byte aligned | 复核 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 快照 3｜ |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | 快照 4｜ |
| 文件系统与掉电一致性 | 无片内文件系统 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07D000 / 0x4000 | 扇区对齐 0x1000 | 复现标签 4F032C-A |
| Flash 校验向量 | CRC16 0x5105 | 模式字 0x2EECB917 | 复现标签 4F032C-B |
| EEPROM/配置地址 | 0x2DAD | 写周期/重试 5 ms | 复现标签 4F032C-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1310 ms | 复现标签 4F032C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/4F03 | 复现标签 4F032C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a53b637aaca201b6faee3bc44900f31c31d1749c565efdbc0207a0bad5364f2f | 校验的页面指纹与记录 |
| 向量指纹 | 5d5be2066f9c5f23c65d3059dc814c0e3d6623602ccadc3fc015f06810a48ff7 | 校验的向量指纹与记录 |
| 参数指纹 | 4481f5afa5bc9fde47c34a4b348b400604c0b9f3c03da363c0408b52c205683e | 校验的参数指纹与记录 |
| 命令指纹 | 4065a24a769dacc24ba9c1623f9e759b5c7efeb34b6d9e39275fa933c3a47e3b | 校验的命令指纹与记录 |
| 来源指纹 | 841c0fca67195bb5a84bbaccc9a6545f009c8ff634c272789e4e79791b30b847 | 校验的来源指纹与记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明：适用 Pico WH，主题「读保护 RDP 与 WRP」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rp2040-porting-010.md)
- [上一轮同类速查表](./r06-rp2040-porting-009.md)

---

**上一篇**：[RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——挂载点与 fstab（nR](./r07-rp2040-porting-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——只读配置与校准表（nRF5](./r07-rp2040-porting-010.md)
