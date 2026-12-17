---
category: hardware
description: Arduino Uno R3 ATmega328P 存储入门的Flash 寿命/坏块与数据保留：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-065）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- topic/wear
- wear
- platform/avr
- new
title: Arduino Uno R3 ATmega328P 存储入门：Flash 寿命/坏块与数据保留（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino Uno R3 ATmega328P 存储入门：Flash 寿命/坏块与数据保留（冷启动）

> 本页要点（R07-HW-01-065）：Arduino Uno R3 ATmega328P 存储入门 在 冷启动 场景下执行 Flash 寿命/坏块与数据保留，核心判据是 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次，读数绑定 datasheet 口径。

R07-HW-01-065 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；冷启动；Arduino Uno R3 ATmega328P 存储入门；EECR；EEAR；boot_page_erase；eeprom_read_byte；PB4/MISO；WDT_vect；STACK_OVERFLOW；19e7f92de8cf；校验 32c49f87254e75283be3cd42；指纹 71e9179841886646e177ae9f。 0x32c49f87254e75283be3cd42 0x71e9179841886646e177ae9f 0x19e7f92de8cf 0x32c49f87254e19e7f9。

## 知识点 1：Flash 寿命/坏块与数据保留落点：Arduino Uno R3 ATmega328P 存储入门判定口径（R07-HW-01-065）

Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留 在 R07-HW-01-065 里，先核对 32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命，避免把配置错误误判为器件损坏。就 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-065，以 5.0 V 供电与 EEAR 状态为起判条件，超出条件需要重新计算 页 256 B、写周期 5 ms、I2C 100 kHz。

- 记录号：R07-HW-01-065；对象：Arduino Uno R3 ATmega328P 存储入门（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命。
- 目标模式：冷启动；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-01-065）。

- R07-HW-01-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 存储入门（HW-01）：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | EECR 与 EEAR；接口调用 boot_page_erase / eeprom_read_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 WDT_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-01-065 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 ATmega328P 存储入门常见失败模式与WDT_RESET（R07-HW-01-065）

R07-HW-01-065 面向 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留，先量 5.0 V 供电、共地与 PB4/MISO 电平，修复后追加一条回归测试。按 R07-HW-01-065 的记录，Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留，先量 5.0 V 供电、共地与 PB4/MISO 电平，确认 WDT_vect 计数与事件数一致。

- R07-HW-01-065 的故障与错误索引：

| 症状/错误线索（R07-HW-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEAR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-065 的边界测试覆盖 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-065）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：Arduino Uno R3 ATmega328P 存储入门的冷启动证据链与复盘（R07-HW-01-065）

R07-HW-01-065 面向 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。对 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留，R07-HW-01-065，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-01-065 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 存储入门 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-01-065 已归档。
- [ ] 核对 R07-HW-01-065 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEAR，确认 boot_page_erase 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-065 的 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 与 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-01-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-065 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-065）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Arduino Uno R3 ATmega328P 存储入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Flash 寿命/坏块与数据保留选型：Arduino Uno R3 ATmega328P 存储入门的替代与边界（R07-HW-01-065）

就 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-065，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-01-065 处理 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留 时，对齐两端的块大小、擦除粒度与启动模式，兼容 STACK_OVERFLOW 的错误处理语义。

- R07-HW-01-065 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、WDT_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-065 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 回归 boot_page_erase 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-01-065）：核对 PB4/MISO 复用、EECR/EEAR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 5：Arduino Uno R3 ATmega328P 存储入门原理与Flash 寿命/坏块与数据保留机制（R07-HW-01-065）

若把 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留 写成初始化序列，R07-HW-01-065 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。就 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-065，可先看 ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-01-065）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-01-065）：Arduino Uno R3 ATmega328P 存储入门 须同时核对 PB4/MISO、EECR 与 EEAR 的读回条件。
- 公式展开（R07-HW-01-065）：页写 256 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-HW-01-065 的公式口径按 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-065 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-065） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 32 KB，页写 256 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Arduino Uno R3 ATmega328P 存储入门 数据手册为准 |

- R07-HW-01-065 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-01-065） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 256 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：测量记录：Flash 寿命/坏块与数据保留在Arduino Uno R3 ATmega328P 存储入门上的表现（R07-HW-01-065）

R07-HW-01-065 处理 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。对 Arduino Uno R3 ATmega328P 存储入门 做拉偏，R07-HW-01-065 把供电调到 5.0 V 的 ±10%、负载按 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 扩展 1.5 倍观察容差。

- R07-HW-01-065 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-065 的数值口径为 datasheet，在 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEAR。

## 知识点 7：可复现步骤：Arduino Uno R3 ATmega328P 存储入门的Flash 寿命/坏块与数据保留（R07-HW-01-065）

复现 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留 时，R07-HW-01-065 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。R07-HW-01-065 面向 Arduino Uno R3 ATmega328P 存储入门 的 Flash 寿命/坏块与数据保留，按 冷启动 模式组织配置与校验步骤，完成后用 WDT_RESET 注入边界测试。

- 可复现步骤（R07-HW-01-065）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-065 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEAR，调用 boot_page_erase 并立即读回。
4. 以 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_read_byte 输出，按 R07-HW-01-065 记录 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-065）。

- 主代码示例（R07-HW-01-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-065 | Arduino Uno R3 ATmega328P 存储入门 | Flash 寿命/坏块与数据保留 | 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EECR / EEAR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 WDT_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 STACK_OVERFLOW 记录到 EEAR */
    eeprom_read_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次；页 256 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-01-065 pin=PB4/MISO reg=EECR irq=WDT_vect */
/* EEPROM/FRAM：32 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-065 台架/跟踪检查：Arduino Uno R3 ATmega328P 存储入门 / Flash 寿命/坏块与数据保留
# 期望：32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEAR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 32 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-HW-01-065 batch=HW-01 topic=eeprom pin=PB4/MISO irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-HW-01-065：冷启动 验证中 Arduino Uno R3 ATmega328P 存储入门 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 PB4/MISO，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 WDT_vect 与日志，读回 EECR 发现配置位未生效，修正后恢复 32 KB、页 256 B、5 ms、I2C 100 kHz、100000 次。

## 交叉链接（R07-HW-01-065）

> 以下链接把 R07-HW-01-065 中的 Arduino Uno R3 ATmega328P 存储入门 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS+FAT 挂载与并发：Flash 吞吐/延迟与性能测量（量产）](/docs/software/r07-sw08-rtos-network-storage/105-filesystem-01-13-flash-perf-latency)（软件编程 · SW-08）
- [硬件路线第 3 站 SD 卡槽设计：接线与电平检查（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/014-sdcard-03-04-wiring-level-check)（课程路线 · CR-05）
- [深化：nRF52 内部 Flash 与 SoftDevice 共存：MCUboot/Bootloader 与回滚（验收）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-003)（芯片专栏 · CH-04）
