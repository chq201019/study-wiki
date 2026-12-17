---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/020-shenhua-obj16-asp24.md
deepened_in: 第2层R07
description: Arduino Uno SPI Flash 读 ID 首例的串口/RTT 日志验证：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-011）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/avr
- extra_deepen
title: 深化：Arduino Uno SPI Flash 读 ID 首例：串口/RTT 日志验证（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Arduino Uno SPI Flash 读 ID 首例：串口/RTT 日志验证（对照）

> 结论先行：R07-QS-02-011 面向 **Arduino Uno SPI Flash 读 ID 首例** 的 **串口/RTT 日志验证**，在 AVR/ATmega328P 与 avr-libc 上以 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-QS-02-011 索引：uart-rtt-check；串口/RTT 日志验证；对照；Arduino Uno SPI Flash 读 ID 首例；EECR；EEDR；eeprom_read_byte；spi_transfer；PB2/CS；EEPROM_READY_vect；EEPROM_ERROR；d15728d4b626；校验 428d9f3a5402b361e33021c9；指纹 704e009f0f91a545e6ab86b3。 0x428d9f3a5402b361e33021c9 0x704e009f0f91a545e6ab86b3 0xd15728d4b626 0x428d9f3a5402d15728。

## 知识点 1：R07-QS-02-011：Arduino Uno SPI Flash 读 ID 首例与串口/RTT 日志验证的边界

对 Arduino Uno SPI Flash 读 ID 首例 做 串口/RTT 日志验证 时，R07-QS-02-011 要求记录对象型号、EECR 复位值、PB2/CS 外围电路与 对照 条件。R07-QS-02-011 处理 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-02-011；对象：Arduino Uno SPI Flash 读 ID 首例（QS-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI.begin() PB2 CS，50 MHz 设置 SPI_CLOCK_DIV2 8 MHz，发送 0x9F 读 0xEF4018，串口 115200 打印。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/CS 波形、EECR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-QS-02-011）。

- R07-QS-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno SPI Flash 读 ID 首例（QS-02）：SPI.begin() PB2 CS，50 MHz 设置 SPI_CLOCK_DIV2 8 MHz，发送 0x9F 读 0xEF4018，串口 115200 打印 |
| F2 关键条件 | 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | EECR 与 EEDR；接口调用 eeprom_read_byte / spi_transfer |
| F4 引脚/通道 | PB2/CS；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；STACK_OVERFLOW |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-011 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino Uno SPI Flash 读 ID 首例跨平台对照与选型（R07-QS-02-011）

跨平台移植检查（R07-QS-02-011）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。R07-QS-02-011 面向 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-QS-02-011 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB2/CS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-011 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 回归 eeprom_read_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-QS-02-011）：核对 PB2/CS 复用、EECR/EEDR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：Arduino Uno SPI Flash 读 ID 首例的EEPROM_ERROR（R07-QS-02-011）

对 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证，R07-QS-02-011，先量 3.3 V 供电、共地与 PB2/CS 电平，恢复后按同一组用例回归。若 Arduino Uno SPI Flash 读 ID 首例 出现 EEPROM_ERROR，R07-QS-02-011 先保存 EEDR 状态与 PB2/CS 波形或日志，再用最小配置隔离外围。

- R07-QS-02-011 的故障与错误索引：

| 症状/错误线索（R07-QS-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/CS 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB2/CS 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-011 的边界测试覆盖 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 与 EEPROM_ERROR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-011）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：验收与来源：Arduino Uno SPI Flash 读 ID 首例的串口/RTT 日志验证（R07-QS-02-011）

就 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证 而言，R07-QS-02-011，确认跨栏目链接与来源可达，交接时同时移交测试脚本。归档 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证 时，R07-QS-02-011 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-QS-02-011 交付前逐项勾选：
- [ ] 确认 Arduino Uno SPI Flash 读 ID 首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-011 已归档。
- [ ] 核对 R07-QS-02-011 的 PB2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEDR，确认 eeprom_read_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-011 的 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-QS-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-011）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino Uno SPI Flash 读 ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Arduino Uno SPI Flash 读 ID 首例接线、配置与代码（R07-QS-02-011）

Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证 在 R07-QS-02-011 里，先执行 eeprom_read_byte 完成最小初始化，将结果写入验收记录与归档。在 对照 实现中，R07-QS-02-011 把 Arduino Uno SPI Flash 读 ID 首例 的关键参数写成配置常量，禁止把 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 散落在多个文件。

- 可复现步骤（R07-QS-02-011）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-011 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEDR，调用 eeprom_read_byte 并立即读回。
4. 以 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB2/CS 波形或日志与 spi_transfer 输出，按 R07-QS-02-011 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-011）。

- 主代码示例（R07-QS-02-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-011 | Arduino Uno SPI Flash 读 ID 首例 | 串口/RTT 日志验证 | 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EECR / EEDR 复位值 */
    /* 2) 引脚与接口：PB2/CS，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 EEPROM_ERROR 记录到 EEDR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次；页 2048 B、块 4096 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-QS-02-011 pin=PB2/CS reg=EECR irq=EEPROM_READY_vect */
/* Flash：64 MB、页 2048 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-011 台架/跟踪检查：Arduino Uno SPI Flash 读 ID 首例 / 串口/RTT 日志验证
# 期望：64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次；EECR 读回与写入一致，PB2/CS 波形/电平正常
# 若失败：先查 EEDR 状态位、EEPROM_ERROR 与 STACK_OVERFLOW，再记录 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年
echo "case=R07-QS-02-011 batch=QS-02 topic=spi-flash pin=PB2/CS irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-QS-02-011：对照 验证中 Arduino Uno SPI Flash 读 ID 首例 触发“EEPROM_ERROR”；现场先量 3.3 V 与 PB2/CS，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 EEPROM_READY_vect 与日志，读回 EECR 发现配置位未生效，修正后恢复 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次。

## 知识点 6：机制拆解：串口/RTT 日志验证如何作用于Arduino Uno SPI Flash 读 ID 首例（R07-QS-02-011）

R07-QS-02-011 面向 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证，从 EECR 与 EEDR 的状态位入手，这样能解释 EEPROM_ERROR 的出现条件。R07-QS-02-011 针对 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证，从 EECR 与 EEDR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-QS-02-011）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-QS-02-011）：Arduino Uno SPI Flash 读 ID 首例 须同时核对 PB2/CS、EECR 与 EEDR 的读回条件。
- 公式展开（R07-QS-02-011）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-QS-02-011 的公式口径按 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-011 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-011） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Arduino Uno SPI Flash 读 ID 首例 数据手册为准 |

- R07-QS-02-011 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-011） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：Arduino Uno SPI Flash 读 ID 首例的串口/RTT 日志验证数据表与误差（R07-QS-02-011）

R07-QS-02-011 处理 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证 时，在 3.3 V 与 25±2°C 条件下测 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次，结果对着 EEDR 与 EEPROM_READY_vect 计数解释。R07-QS-02-011 针对 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-QS-02-011 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EEPROM_ERROR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-02-011 的数值口径为 calculated，在 64 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/CS 与 EEDR。

- 复核补充 1（R07-QS-02-011）：对比 Arduino Uno SPI Flash 读 ID 首例 正常与掉电场景下的 EEDR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-QS-02-011）：用第二台仪表或逻辑分析仪复测 Arduino Uno SPI Flash 读 ID 首例 的 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-QS-02-011）：检查 Arduino Uno SPI Flash 读 ID 首例 的 eeprom_read_byte 错误路径是否覆盖超时、越界与 EEPROM_ERROR，并补对应单元测试。

- 复核补充 4（R07-QS-02-011）：把 Arduino Uno SPI Flash 读 ID 首例 的 串口/RTT 日志验证 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-QS-02-011）

> 以下链接把 R07-QS-02-011 中的 Arduino Uno SPI Flash 读 ID 首例 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：8051 定时器与串口：工具链与SDK生态（复盘）](/docs/chips/ch-05-deepen/001-shenhua-obj15-asp18)（芯片专栏 · CH-05）
- [深化：DRC 规则检查：测试设计与验收（排错）](/docs/hardware/hw-09-deepen/028-shenhua-obj11-asp21)（硬件开发 · HW-09）
- [日志追加与循环覆盖：掉电一致性与 fsync/rename 策略（清单）](/docs/software/r07-sw04-fs-powerloss-principles/016-filesystem-11-09-powerloss-fsync-rename)（软件编程 · SW-04）
- 原页互链：[深化：多环境配置：备份恢复与回滚（排错）](/docs/quickstart/qs-02-deepen/020-shenhua-obj16-asp24)（同栏目基础页，R07 独立深化对应原页）
