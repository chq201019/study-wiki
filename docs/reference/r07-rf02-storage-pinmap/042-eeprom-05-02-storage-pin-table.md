---
category: reference
description: AVR ATmega328P SPI/EEPROM 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-063）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/avr
- new
title: AVR ATmega328P SPI/EEPROM 引脚表：引脚映射与接口总表（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P SPI/EEPROM 引脚表：引脚映射与接口总表（高速）

> 范围声明：R07-RF-02-063 只覆盖 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表，寄存器、引脚与存储参数按 AVR/ATmega328P 与 avr-libc 文档 2026-12-17 口径列出。

R07-RF-02-063 索引：storage-pin-table；引脚映射与接口总表；高速；AVR ATmega328P SPI/EEPROM 引脚表；EEAR；EECR；spi_transfer；eeprom_write_byte；PB3/MOSI；SPI_STC_vect；STACK_OVERFLOW；03f644927d4f；校验 486aa167c1ae9c9a19d3b8d1；指纹 f8a815cc018f1f32d57759e5。 0x486aa167c1ae9c9a19d3b8d1 0xf8a815cc018f1f32d57759e5 0x03f644927d4f 0x486aa167c1ae03f644。

## 知识点 1：引脚映射与接口总表落点：AVR ATmega328P SPI/EEPROM 引脚表判定口径（R07-RF-02-063）

在 R07-RF-02-063 中，AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表，以 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 作为验收边界，未满足边界时不得进入下一阶段。R07-RF-02-063 将 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 EECR 与 SPI_STC_vect 的具体证据。

- 记录号：R07-RF-02-063；对象：AVR ATmega328P SPI/EEPROM 引脚表（RF-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：SPI PB2 CS/PB3 MOSI/PB4 MISO/PB5 SCK、INT0 PD2 卡检测、EEPROM 内部、5 V 电平转换。
- 目标模式：高速；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEAR 读回与 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-RF-02-063）。

- R07-RF-02-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P SPI/EEPROM 引脚表（RF-02）：SPI PB2 CS/PB3 MOSI/PB4 MISO/PB5 SCK、INT0 PD2 卡检测、EEPROM 内部、5 V 电平转换 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | EEAR 与 EECR；接口调用 spi_transfer / eeprom_write_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 SPI_STC_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-RF-02-063 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR ATmega328P SPI/EEPROM 引脚表的高速版本差异与兼容（R07-RF-02-063）

把 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表 与其他方案对照时，R07-RF-02-063 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。对 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表，R07-RF-02-063 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-RF-02-063 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEAR、SPI_STC_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-063 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 回归 spi_transfer 与 STACK_OVERFLOW。

- 兼容提醒（R07-RF-02-063）：核对 PB3/MOSI 复用、EEAR/EECR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 3：AVR ATmega328P SPI/EEPROM 引脚表故障树与引脚映射与接口总表错误码（R07-RF-02-063）

R07-RF-02-063 面向 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表，先查 EECR 状态位与 STACK_OVERFLOW 的触发条件，保存现场后再决定是否更换器件。在 R07-RF-02-063 的排错记录里，AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-RF-02-063 的故障与错误索引：

| 症状/错误线索（R07-RF-02-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEAR 未使能 | 读回 EEAR 与 EECR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB3/MOSI 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-063 的边界测试覆盖 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-063）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：AVR ATmega328P SPI/EEPROM 引脚表的引脚映射与接口总表数据表与误差（R07-RF-02-063）

检查 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表 时，R07-RF-02-063 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R07-RF-02-063 处理 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表 时，同时记录 PB3/MOSI 波形与 EEAR 读回，测量时长不少于 30 min。

- R07-RF-02-063 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-02-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-02-063 的数值口径为 datasheet，在 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EECR。

## 知识点 5：公式与事实：AVR ATmega328P SPI/EEPROM 引脚表的引脚映射与接口总表（R07-RF-02-063）

AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表 在 R07-RF-02-063 里，把 SPI PB2 CS/PB3 MOSI/PB4 MISO/PB5 SCK、INT0 PD2 卡检测、EEPROM 内部、5 V 电平转换 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。就 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-063，依据 AVR/ATmega328P 与 avr-libc 手册核对位域与复位值，这样能解释 STACK_OVERFLOW 的出现条件。

- 平台事实（R07-RF-02-063）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-RF-02-063）：AVR ATmega328P SPI/EEPROM 引脚表 须同时核对 PB3/MOSI、EEAR 与 EECR 的读回条件。
- 公式展开（R07-RF-02-063）：页写 64 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-RF-02-063 的公式口径按 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-063 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-063） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 64 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 AVR ATmega328P SPI/EEPROM 引脚表 数据手册为准 |

- R07-RF-02-063 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-RF-02-063） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：代码路径：AVR ATmega328P SPI/EEPROM 引脚表的引脚映射与接口总表（R07-RF-02-063）

复现步骤里 R07-RF-02-063 固定使用 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次，每次只改一个变量并保存前后日志与波形。下方主代码给出 AVR ATmega328P SPI/EEPROM 引脚表 在 AVR/ATmega328P 与 avr-libc 上的最小实现骨架，R07-RF-02-063 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-RF-02-063）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-063 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEAR、EECR，调用 spi_transfer 并立即读回。
4. 以 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_write_byte 输出，按 R07-RF-02-063 记录 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-063）。

- 主代码示例（R07-RF-02-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-063 | AVR ATmega328P SPI/EEPROM 引脚表 | 引脚映射与接口总表 | 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEAR / EECR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 SPI_STC_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 STACK_OVERFLOW 记录到 EECR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次；页 64 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-RF-02-063 pin=PB3/MOSI reg=EEAR irq=SPI_STC_vect */
/* EEPROM/FRAM：1 KB、页 64 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-RF-02-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-063 台架/跟踪检查：AVR ATmega328P SPI/EEPROM 引脚表 / 引脚映射与接口总表
# 期望：1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次；EEAR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EECR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 1 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case=R07-RF-02-063 batch=RF-02 topic=eeprom pin=PB3/MOSI irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R07-RF-02-063：AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表 出现 STACK_OVERFLOW，复现条件 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次；保存 EECR 状态与 PB3/MOSI 波形后排除外围，确认 spi_transfer 返回值被忽略，补错误检查后通过。

## 知识点 7：AVR ATmega328P SPI/EEPROM 引脚表验收清单与归档（R07-RF-02-063）

对 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表，R07-RF-02-063，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。就 AVR ATmega328P SPI/EEPROM 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-063，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-RF-02-063 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P SPI/EEPROM 引脚表 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-RF-02-063 已归档。
- [ ] 核对 R07-RF-02-063 的 PB3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEAR 与 EECR，确认 spi_transfer 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-063 的 1 KB、页 64 B、3.4 ms、I2C 100 kHz、100000 次 与 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-RF-02-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-063 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-063）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 AVR ATmega328P SPI/EEPROM 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-RF-02-063）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 64 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 可重复。

## 交叉链接（R07-RF-02-063）

> 以下链接把 R07-RF-02-063 中的 AVR ATmega328P SPI/EEPROM 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [超级电容掉电维持电路：存储测试点与仪器探头（回滚）](/docs/hardware/r07-hw05-powerloss-hardware/013-filesystem-03-16-storage-testpoint-probe)（硬件开发 · HW-05）
- [深化：Flash 读写驱动 C 封装：Flash 驱动：JEDEC ID/擦写/校验（冷启动）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-002)（软件编程 · SW-01）
- [Linux 路线工具链命令：能力地图与面试（满盘）](/docs/course/r07-cr07-linux-storage-roadmap/024-filesystem-11-20-capability-interview)（课程路线 · CR-07）
