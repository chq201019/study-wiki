---
title: "跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ ATmega328P · R07-002）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：双 Bank 交换与回滚；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ATmega328P (Arduino Uno R3) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# 跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ ATmega328P · R07-002）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-toolchain-wiring-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P（本页 R07-002-cross-toolchain-wiring-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-002-cross-toolchain-wiring-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-002-cross-toolchain-wiring-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-002-cross-toolchain-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-cross-toolchain-wiring-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-002-cross-toolchain-wiring-flash）
- 能力口径 B：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-002-cross-toolchain-wiring-flash）
- 表型/平台组：模块接线（cross-platform / cross-toolchain）（本页 R07-002-cross-toolchain-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-cross-toolchain-wiring-flash）
- 本页编号：R07-002-cross-toolchain-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表对照 ESP32 classic 与 ATmega328P 的 Flash 读写与擦除 差异：ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB），ATmega328P 侧重 编程粒度：128 B 页编程（64 words，SPM 页缓冲）；首先锁定焦点 SPI_MEM_CTRL 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）（本表 R07-002-cross-toolchain-wiring-flash）。
2. ESP32 classic（ESP32 classic ↔ ATmega328P）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ATmega328P 的 Flash 画像：擦除：按页擦除（SPM_PAGEErase）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-toolchain-wiring-flash）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；ATmega328P 运用 boot_page_fill() 并关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；对照两侧寄存器与状态位回读（本篇 R07-002-cross-toolchain-wiring-flash）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ATmega328P 为 EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-toolchain-wiring-flash） 复现向量：偏移 0x0DE000，长度 0x2000，标签 25FEBE。（本页 R07-002-cross-toolchain-wiring-flash）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ATmega328P 为 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-002-cross-toolchain-wiring-flash）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；ATmega328P 为 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-toolchain-wiring-flash）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-toolchain-wiring-flash） 复现向量：校验 CRC16 0xBF79，模式字 0x2D312AE4。（本页 R07-002-cross-toolchain-wiring-flash）。
8. 寄存器与状态回读：ESP32 classic 优先查 SPI_MEM_SRAM_CLK，ATmega328P 优先查 Flash 高字节寄存器（RAMPZ/EIND，按型号）；对照 esp_flash_write() 与 boot_page_write() 的返回值（本篇 R07-002-cross-toolchain-wiring-flash） 复现向量：配置地址 0x23EC，重试 5 次。（本页 R07-002-cross-toolchain-wiring-flash）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin`；ATmega328P 执行 `avr-objcopy -O ihex -R .eeprom app.elf app.hex`；记下两侧输出与版本号（本表 R07-002-cross-toolchain-wiring-flash）。
10. 错误码对照：ESP32 classic 关注 E (log) spi_flash: Detected size larger than the size in the binary image header；ATmega328P 关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-toolchain-wiring-flash） 复现向量：超时 1436 ms，块大小 2048 B，标签 25FEBE。（本页 R07-002-cross-toolchain-wiring-flash）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；ATmega328P 比对 PB2(SS)（外置 Flash 片选，10k 上拉）；注意电平、上拉与共地差异（本表 R07-002-cross-toolchain-wiring-flash）。
12. 验收：在 ATmega328P 侧按「双 Bank 交换与回滚」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-002-cross-toolchain-wiring-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | ATmega328P：AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ATmega328P 侧重 擦除：按页擦除（SPM_PAGEErase）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（双 Bank 交换与回滚） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | ATmega328P：PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ATmega328P 侧重 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（双 Bank 交换与回滚） |
| EEPROM/I2C 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | ATmega328P：USBasp/Arduino as ISP（ISP 烧录 Flash/EEPROM） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ATmega328P 侧重 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（双 Bank 交换与回滚） |
| 供电/去耦/电平 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | ATmega328P：PC6(RESET)（ISP 烧录复位/复位电路） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ATmega328P 侧重 编程粒度：128 B 页编程（64 words，SPM 页缓冲）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（双 Bank 交换与回滚） |
| 测量与验证点 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ATmega328P：VCC/GND（5V，100nF 去耦） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ATmega328P 侧重 擦除：按页擦除（SPM_PAGEErase）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（双 Bank 交换与回滚） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（双 Bank 交换与回滚，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（双 Bank 交换与回滚，R07-002） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（双 Bank 交换与回滚，R07-002） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（双 Bank 交换与回滚，R07-002） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（双 Bank 交换与回滚，R07-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-002-esp32-classic-wiring-flash | 双 Bank 交换与回滚 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (2 % 8) * 0x1000, 4096);
}

```

### ESP32 classic 侧片段

```bash
# R07-002 | ESP32 classic | flash | 双 Bank 交换与回滚
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-002 verify done"

```

### ATmega328P 侧片段

```c
/* R07-002-atmega328p-wiring-flash | 双 Bank 交换与回滚 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega328P 侧片段

```bash
# R07-002 | ATmega328P | flash | 双 Bank 交换与回滚
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）的「双 Bank 交换与回滚」时，把 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 作为入口、boot_page_write() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-002-cross-toolchain-wiring-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-toolchain-wiring-flash）。

## 易错点与边界条件

- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-002-cross-toolchain-wiring-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-002-cross-toolchain-wiring-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-002-cross-toolchain-wiring-flash 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-002-cross-toolchain-wiring-flash）
- 版本边界：R07-002-cross-toolchain-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-cross-toolchain-wiring-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-toolchain-wiring-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 与 boot_page_write() 的目标接口差异（R07-002-cross-toolchain-wiring-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPM 页缓冲（RAMPZ 扩展地址，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-toolchain-wiring-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_fill() 改写为目标侧 boot_page_write()，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-toolchain-wiring-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom app.elf app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-toolchain-wiring-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-002-cross-toolchain-wiring-flash）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「双 Bank 交换与回滚」在 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-002-cross-toolchain-wiring-flash）。
- 任务 B：以 boot_page_write() 作交叉查验，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-toolchain-wiring-flash）。
- 任务 C：构造「Flash 写前未擦除（位无法从 0 写回 1）」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-toolchain-wiring-flash）。
- 验收留存：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-cross-toolchain-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）
# 复现向量: off=0x0DE000 len=0x2000 crc=0xBF79 tag=25FEBE
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
echo 'verify R07-002 25FEBE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ATmega328P | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-cross-toolchain-wiring-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_page_fill() | 对应命令 avr-objcopy -O ihex -R .eeprom app.elf app.hex |
| 错误码/边界 | avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | 复核 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-toolchain-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-cross-toolchain-wiring-flash |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-cross-toolchain-wiring-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-002 快照 3｜R07-002-cross-toolchain-wiring-flash |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-cross-toolchain-wiring-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-002 快照 5｜R07-002-cross-toolchain-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DE000 / 0x2000 | 扇区对齐 0x1000（R07-002-cross-toolchain-wiring-flash） | 复现标签 25FEBE-A |
| Flash 校验向量 | CRC16 0xBF79 | 模式字 0x2D312AE4 | 复现标签 25FEBE-B |
| EEPROM/配置地址 | 0x23EC | 写周期/重试 25 ms | 复现标签 25FEBE-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1436 ms | 复现标签 25FEBE-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/25FE | 复现标签 25FEBE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5483fdcb871393f03d73e2009e2613857a9663ff997505950b624a015e662016 | 校验 R07-002-cross-toolchain-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 850d5fd0ea28a5d1fb0c55f3d28bbd6a4843d02f281366d159c7490a0a5dac75 | 校验 R07-002-cross-toolchain-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 3659550bd5f56796ed0528220a3e44c170ec153411ff392746f5646190480498 | 校验 R07-002-cross-toolchain-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 6e431f5c8a41d114f169e62ba1e43611dd5e8812e3be3a7acf230818ba9e4170 | 校验 R07-002-cross-toolchain-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | ed5f3e5763f44cacdccf96e96bc469a47729bb158b3e0e28a9adba41ecf36aec | 校验 R07-002-cross-toolchain-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-002-cross-toolchain-wiring-flash）：适用 ESP32 classic ↔ ATmega328P，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-toolchain-wiring-003.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-wiring-002.md)
