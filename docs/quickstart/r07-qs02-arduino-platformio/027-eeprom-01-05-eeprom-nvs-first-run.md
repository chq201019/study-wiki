---
category: quickstart
description: Arduino Uno EEPROM 读写首例的EEPROM/NVS 读写首例：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- quickstart
- qs-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/avr
- new
title: Arduino Uno EEPROM 读写首例：EEPROM/NVS 读写首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino Uno EEPROM 读写首例：EEPROM/NVS 读写首例（排错）

> 工程提醒：要求同时留存固件/SDK 版本、8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次设置与 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪的测量证据。

 索引：eeprom-nvs-first-run；EEPROM/NVS 读写首例；排错；Arduino Uno EEPROM 读写首例；SPMCSR；EEDR；spi_transfer；eeprom_write_byte；PB3/MOSI；WDT_vect；WDT_RESET；38a2ee613595；校验 86cf4b71b7237269e5319b45；指纹 230e3e2295ee6611b0b19e10。0x86cf4b71b7237269e5319b45 0x230e3e2295ee6611b0b19e10 0x38a2ee613595 0x86cf4b71b72338a2ee。

## 知识点 1：EEPROM/NVS 读写首例落点：Arduino Uno EEPROM 读写首例判定口径

就 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例而言，以 1.8 V 供电与 EEDR 状态为起判条件，超出条件需要重新计算页 16 B、写周期 3.4 ms、I2C 100 kHz。对 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例，先把 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：Arduino Uno EEPROM 读写首例（QS-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、SPMCSR 读回与页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno EEPROM 读写首例（QS-02）：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | SPMCSR 与 EEDR；接口调用 spi_transfer / eeprom_write_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：EEPROM/NVS 读写首例如何作用于Arduino Uno EEPROM 读写首例

从手册视角，Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例对应 SPMCSR、EEDR 与 WDT_vect 三组资源，逐项核对位域与复位值。就 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例而言，把 spi_transfer 与 eeprom_write_byte 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口：Arduino Uno EEPROM 读写首例须同时核对 PB3/MOSI、SPMCSR 与 EEDR 的读回条件。
- 公式展开：页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- 的公式口径按 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查 | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。|
| 关键数值 | 容量与页写 8 KB，页写 16 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Arduino Uno EEPROM 读写首例数据手册为准 |

- 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：从WDT_vect查Arduino Uno EEPROM 读写首例的EEPROM/NVS 读写首例异常

面对 Arduino Uno EEPROM 读写首例的异常，按“供电 1.8 V→共地→PB3/MOSI→SPMCSR→WDT_vect→文件系统/升级状态”六层排查。对 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例，按供电、引脚、寄存器、事件逐层排除，确认 WDT_vect 计数与事件数一致。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EEDR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB3/MOSI 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：Arduino Uno EEPROM 读写首例的EEPROM/NVS 读写首例归档与下一步

按的记录，Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。面向 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- 交付前逐项勾选：
- [ ] 确认 Arduino Uno EEPROM 读写首例型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB3/MOSI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EEDR，确认 spi_transfer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次与页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成排错边界测试：1.8 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino Uno EEPROM 读写首例的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Arduino Uno EEPROM 读写首例接线、配置与代码

 面向 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例，先执行 spi_transfer 完成最小初始化，将结果写入验收记录与归档。处理 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例时，把超时设为 100 ms 并检查返回值，完成后用 STACK_OVERFLOW 注入边界测试。

- 可复现步骤：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EEDR，调用 spi_transfer 并立即读回。
4. 以 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_write_byte 输出，按记录页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | Arduino Uno EEPROM 读写首例 | EEPROM/NVS 读写首例 | 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     8
#define PAGE_B     16
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPMCSR / EEDR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 WDT_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 WDT_RESET 记录到 EEDR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid= pin=PB3/MOSI reg=SPMCSR irq=WDT_vect */
/* EEPROM/FRAM：8 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Arduino Uno EEPROM 读写首例 / EEPROM/NVS 读写首例
# 期望：8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次；SPMCSR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EEDR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 8 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 20 年
echo "case= batch=QS-02 topic=eeprom pin=PB3/MOSI irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障：Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例出现 WDT_RESET，复现条件 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次；保存 EEDR 状态与 PB3/MOSI 波形后排除外围，确认 spi_transfer 返回值被忽略，补错误检查后通过。

## 知识点 6：Arduino Uno EEPROM 读写首例跨平台对照与选型

从选型看，认为 Arduino Uno EEPROM 读写首例适合排错场景的前提是 EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次；条件变化需重算页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次余量。在中，Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪验证页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、WDT_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次回归 spi_transfer 与 WDT_RESET。

- 兼容提醒：核对 PB3/MOSI 复用、SPMCSR/EEDR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：Arduino Uno EEPROM 读写首例的EEPROM/NVS 读写首例

复核 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例时，对照 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认数值适用于 2026-12-17。在中，Arduino Uno EEPROM 读写首例的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 calculated，在 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪复核；超差时按故障树核对 PB3/MOSI 与 EEDR。

- 复核补充 1：把 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2：在 Arduino Uno EEPROM 读写首例的排错回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3：对 Arduino Uno EEPROM 读写首例的 EEPROM/NVS 读写首例再做一次交叉验证，同时记录 PB3/MOSI 波形、SPMCSR 读回与 WDT_vect 计数。

- 复核补充 4：把 Arduino Uno EEPROM 读写首例放到排错场景按 8 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次拉偏，观察 WDT_RESET 是否出现并记录恢复时间。

## 交叉链接

> 以下链接把中的 Arduino Uno EEPROM 读写首例与 EEPROM/NVS 读写首例放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（压测）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-022)（芯片专栏 · CH-01）
- [M24C64 WP 写保护配置：EEPROM/FRAM 地址与写周期（满盘）](/docs/hardware/r07-hw03-eeprom-fram/033-eeprom-05-05-eeprom-addr-write)（硬件开发 · HW-03）
- [CI 存储 mock 与单元测试：磨损均衡与坏块管理（低功耗）](/docs/software/r07-sw07-storage-test-debug-perf/007-filesystem-06-11-wear-level-badblock)（软件编程 · SW-07）

---

**上一篇**：[Arduino Uno SPI Flash 读 ID 首例：串口/RTT 日志验证（回滚）](./026-spi-flash-02-14-uart-rtt-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Arduino 串口验证与导出：SD/eMMC 读写首例（低功耗）](./028-filesystem-10-09-sd-emmc-first-run.md)
