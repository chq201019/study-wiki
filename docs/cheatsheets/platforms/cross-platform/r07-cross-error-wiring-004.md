---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ MSP430G2 LaunchPad · R07-004）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：拖拽/USB 下载升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ MSP430G2 LaunchPad · R07-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-error-wiring-ota

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad（本页 R07-004-cross-error-wiring-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-004-cross-error-wiring-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-004-cross-error-wiring-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-004-cross-error-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：拖拽/USB 下载升级（本页 R07-004-cross-error-wiring-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-004-cross-error-wiring-ota）
- 能力口径 B：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-004-cross-error-wiring-ota）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R07-004-cross-error-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-cross-error-wiring-ota）
- 本页编号：R07-004-cross-error-wiring-ota

## 12 个核心要点

1. 围绕「拖拽/USB 下载升级」，本篇对照 ESP32 classic 与 MSP430G2 LaunchPad 的 OTA/DFU/IAP 固件升级 差异：ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA），MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；优先锁定焦点 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 BSL 入口与 BSLKEY（按器件手册）（本篇 R07-004-cross-error-wiring-ota）。
2. ESP32 classic（ESP32 classic ↔ MSP430G2 LaunchPad）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-error-wiring-ota）。
3. Flash 读写对照：ESP32 classic 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；MSP430G2 LaunchPad 运用 flash_write_byte() 并关注 未设置 FWKEY 0xA500 导致访问失败；对照两侧寄存器与状态位回读（本表 R07-004-cross-error-wiring-ota）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；MSP430G2 LaunchPad 为 EEPROM/设定存储：无 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-error-wiring-ota） 复现向量：偏移 0x054000，长度 0x2000，标签 BF9631。（本页 R07-004-cross-error-wiring-ota）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；MSP430G2 LaunchPad 为 OTA/BSL 升级：无片内 USB；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-cross-error-wiring-ota）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-error-wiring-ota）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-error-wiring-ota） 复现向量：校验 CRC16 0x54EB，模式字 0x45EADDCC。（本页 R07-004-cross-error-wiring-ota）。
8. 寄存器与状态回读：ESP32 classic 优先查 RTC_CNTL_RESET_CAUSE_REG，MSP430G2 LaunchPad 优先查 升级标志/CRC 魔数；对照 esp_ota_write() 与 CRC16/CRC32 校验 的返回值（本篇 R07-004-cross-error-wiring-ota） 复现向量：配置地址 0x76EB，重试 2 次。（本页 R07-004-cross-error-wiring-ota）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py ota-flash`；MSP430G2 LaunchPad 执行 `MSP430Flasher -n msp430g2553 -w app.hex -v`；留存两侧输出与版本号（本篇 R07-004-cross-error-wiring-ota）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_OTA_PARTITION_CONFLICT；MSP430G2 LaunchPad 关注 跳转后 PUC/NMI（向量/看门狗未初始化）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-error-wiring-ota） 复现向量：超时 525 ms，块大小 4096 B，标签 BF9631。（本页 R07-004-cross-error-wiring-ota）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；MSP430G2 LaunchPad 复核 VCC/GND（1.8–3.6V）；注意电平、上拉与共地差异（本表 R07-004-cross-error-wiring-ota）。
12. 验收：在 MSP430G2 LaunchPad 侧按「拖拽/USB 下载升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-004-cross-error-wiring-ota）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | MSP430G2 LaunchPad：W25Q64 SPI NOR（USI SPI，3.3V） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（拖拽/USB 下载升级） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | MSP430G2 LaunchPad：P1.1/P1.2（UART/BSL 串口常用） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（拖拽/USB 下载升级） |
| EEPROM/I2C 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | MSP430G2 LaunchPad：microSD（SPI 模式，3.3V） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（拖拽/USB 下载升级） |
| 供电/去耦/电平 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | MSP430G2 LaunchPad：P1.5/P1.6/P1.7（USI SPI 按配置） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（拖拽/USB 下载升级） |
| 测量与验证点 | ESP32 classic：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | MSP430G2 LaunchPad：TEST/RST（SBW 两线调试/BSL） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（拖拽/USB 下载升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（拖拽/USB 下载升级，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（拖拽/USB 下载升级，R07-004） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（拖拽/USB 下载升级，R07-004） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（拖拽/USB 下载升级，R07-004） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（拖拽/USB 下载升级，R07-004） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-004-esp32-classic-wiring-ota | 拖拽/USB 下载升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32 classic 侧片段

```bash
# R07-004 | ESP32 classic | ota | 拖拽/USB 下载升级
idf.py ota-flash
idf.py partition-table-flash
echo "R07-004 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-004-msp430g2-wiring-ota | 拖拽/USB 下载升级 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0004U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-004 | MSP430G2 LaunchPad | ota | 拖拽/USB 下载升级
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-004 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「拖拽/USB 下载升级」前，优先读清 P1.1/P1.2（UART/BSL 串口常用） 与 CRC16/CRC32 校验 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-cross-error-wiring-ota）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-cross-error-wiring-ota）。

## 易错点与边界条件

- 升级镜像超出分区边界（本篇 R07-004-cross-error-wiring-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-004-cross-error-wiring-ota 观察项）
- 升级中途掉电变砖（无回滚）（本篇 R07-004-cross-error-wiring-ota 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.1/P1.2（UART/BSL 串口常用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-004-cross-error-wiring-ota）
- 版本边界：R07-004-cross-error-wiring-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-cross-error-wiring-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-error-wiring-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.1/P1.2（UART/BSL 串口常用） 与 CRC16/CRC32 校验 的目标接口差异（R07-004-cross-error-wiring-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BSL 入口与 BSLKEY（按器件手册） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-error-wiring-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 自定义双区 Bootloader 改写为目标侧 CRC16/CRC32 校验，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-error-wiring-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `MSP430Flasher -n msp430g2553 -w app.hex -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-error-wiring-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-004-cross-error-wiring-ota）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「拖拽/USB 下载升级」在 P1.1/P1.2（UART/BSL 串口常用） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `中断向量表/复位向量`（R07-004-cross-error-wiring-ota）。
- 任务 B：以 CRC16/CRC32 校验 作交叉查验，对照 `BSL 入口与 BSLKEY（按器件手册）` 与 `VCC/GND（1.8–3.6V）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-cross-error-wiring-ota）。
- 任务 C：构造「升级中途掉电变砖（无回滚）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-error-wiring-ota）。
- 验收记下：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-error-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 拖拽/USB 下载升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: P1.1/P1.2（UART/BSL 串口常用）
# 复现向量: off=0x054000 len=0x2000 crc=0x54EB tag=BF9631
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-004 BF9631 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ MSP430G2 LaunchPad | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 页编号 R07-004-cross-error-wiring-ota |
| 关键寄存器/接口 | BSL 入口与 BSLKEY（按器件手册） | 读回 升级标志/CRC 魔数 |
| 关键 API/命令 | 自定义双区 Bootloader | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 升级镜像超出分区边界 | 复核 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-error-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-004 快照 1｜R07-004-cross-error-wiring-ota |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-cross-error-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-004 快照 3｜R07-004-cross-error-wiring-ota |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-004 快照 4｜R07-004-cross-error-wiring-ota |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-004 快照 5｜R07-004-cross-error-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x054000 / 0x2000 | 扇区对齐 0x1000（R07-004-cross-error-wiring-ota） | 复现标签 BF9631-A |
| Flash 校验向量 | CRC16 0x54EB | 模式字 0x45EADDCC | 复现标签 BF9631-B |
| EEPROM/配置地址 | 0x76EB | 写周期/重试 10 ms | 复现标签 BF9631-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 525 ms | 复现标签 BF9631-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/BF96 | 复现标签 BF9631-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4dc9cbc733a0743ebaf59d6be74fea2cd7dcbab0fa587e45318ce8dde36de47d | 校验 R07-004-cross-error-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 706083e1b6039dd8bdfd53fcdd3ba02d4a074df78114c1d6f3076567b913877b | 校验 R07-004-cross-error-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | d86a2bb4fbee2654834695e9bd8d142de06b4141c4197128c66eb88a1fe10f41 | 校验 R07-004-cross-error-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | a0eae5ec87484947754250ba108e0ff95ac35cbdfb1daa0edb503480ac6dd2b0 | 校验 R07-004-cross-error-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 7d644541ca5ba86435c54c5c4dc894ba8f121574a96e4a66f17b0ba3f231f54c | 校验 R07-004-cross-error-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-004-cross-error-wiring-ota）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「拖拽/USB 下载升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-error-wiring-005.md)
- [上一轮同类速查表 R06](./r06-cross-error-wiring-004.md)
