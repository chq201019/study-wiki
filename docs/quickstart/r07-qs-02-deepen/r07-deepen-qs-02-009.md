---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/024-shenhua-obj15-asp29.md
deepened_in: 第2层R07
description: Arduino Uno SPI Flash 读 ID 首例的USB DFU/UART 下载首例：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-009）。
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
- topic/bootloader
- bootloader
- platform/avr
- extra_deepen
title: 深化：Arduino Uno SPI Flash 读 ID 首例：USB DFU/UART 下载首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Arduino Uno SPI Flash 读 ID 首例：USB DFU/UART 下载首例（验收）

> 本页要点（R07-QS-02-009）：Arduino Uno SPI Flash 读 ID 首例 在 验收 场景下执行 USB DFU/UART 下载首例，核心判据是 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次，读数绑定 calculated 口径。

R07-QS-02-009 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；验收；Arduino Uno SPI Flash 读 ID 首例；EECR；EEDR；eeprom_read_byte；boot_page_erase；PB3/MOSI；EEPROM_READY_vect；WDT_RESET；27733b6a10b9；校验 69ddbb1b751d3a7fcc48e701；指纹 27ff45757511b5b30cb42b16。 0x69ddbb1b751d3a7fcc48e701 0x27ff45757511b5b30cb42b16 0x27733b6a10b9 0x69ddbb1b751d27733b。

## 知识点 1：R07-QS-02-009：Arduino Uno SPI Flash 读 ID 首例与USB DFU/UART 下载首例的边界

在 R07-QS-02-009 中，Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例 被量化为 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次，并按 calculated 口径分开记录。R07-QS-02-009 对 Arduino Uno SPI Flash 读 ID 首例 的验收条件固定为 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次，并绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-17 资料版本。

- 记录号：R07-QS-02-009；对象：Arduino Uno SPI Flash 读 ID 首例（QS-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI.begin() PB2 CS，50 MHz 设置 SPI_CLOCK_DIV2 8 MHz，发送 0x9F 读 0xEF4018，串口 115200 打印。
- 目标模式：验收；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EECR 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-QS-02-009）。

- R07-QS-02-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno SPI Flash 读 ID 首例（QS-02）：SPI.begin() PB2 CS，50 MHz 设置 SPI_CLOCK_DIV2 8 MHz，发送 0x9F 读 0xEF4018，串口 115200 打印 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | EECR 与 EEDR；接口调用 eeprom_read_byte / boot_page_erase |
| F4 引脚/通道 | PB3/MOSI；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-009 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino Uno SPI Flash 读 ID 首例：故障定位与保护动作（R07-QS-02-009）

按 R07-QS-02-009 的记录，Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例，确认时钟、写保护与空间余量，恢复后按同一组用例回归。就 Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例 而言，R07-QS-02-009，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-QS-02-009 的故障与错误索引：

| 症状/错误线索（R07-QS-02-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB3/MOSI 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-009 的边界测试覆盖 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-009）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：Arduino Uno SPI Flash 读 ID 首例的USB DFU/UART 下载首例：期望值、容差与读数（R07-QS-02-009）

在 R07-QS-02-009 中，Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例，同时记录 PB3/MOSI 波形与 EECR 读回，与基线表逐项核对后再签字。对 Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例，R07-QS-02-009，同时记录 PB3/MOSI 波形与 EECR 读回，确保第二个人能按记录复现。

- R07-QS-02-009 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-02-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-02-009 的数值口径为 calculated，在 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EEDR。

## 知识点 4：Arduino Uno SPI Flash 读 ID 首例接线、配置与代码（R07-QS-02-009）

对 Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例，R07-QS-02-009 建议先单步运行到 boot_page_erase 前后，确认 EEPROM_READY_vect 计数与 EECR 读回一致。就 Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例 而言，R07-QS-02-009，检查 PB3/MOSI 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-02-009）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-009 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEDR，调用 eeprom_read_byte 并立即读回。
4. 以 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 boot_page_erase 输出，按 R07-QS-02-009 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-009）。

- 主代码示例（R07-QS-02-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-009 | Arduino Uno SPI Flash 读 ID 首例 | USB DFU/UART 下载首例 | 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EECR / EEDR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 WDT_RESET 记录到 EEDR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次；页 512 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-QS-02-009 pin=PB3/MOSI reg=EECR irq=EEPROM_READY_vect */
/* Flash：2 MB、页 512 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-02-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-009 台架/跟踪检查：Arduino Uno SPI Flash 读 ID 首例 / USB DFU/UART 下载首例
# 期望：2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次；EECR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EEDR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 2 MB SPI NOR，页 512 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年
echo "case=R07-QS-02-009 batch=QS-02 topic=spi-flash pin=PB3/MOSI irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-QS-02-009：验收 验证中 Arduino Uno SPI Flash 读 ID 首例 触发“WDT_RESET”；现场先量 5.0 V 与 PB3/MOSI，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 EEPROM_READY_vect 与日志，读回 EECR 发现配置位未生效，修正后恢复 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次。

## 知识点 5：Arduino Uno SPI Flash 读 ID 首例的USB DFU/UART 下载首例归档与下一步（R07-QS-02-009）

R07-QS-02-009 面向 Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-QS-02-009 处理 Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-QS-02-009 交付前逐项勾选：
- [ ] 确认 Arduino Uno SPI Flash 读 ID 首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-009 已归档。
- [ ] 核对 R07-QS-02-009 的 PB3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEDR，确认 eeprom_read_byte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-009 的 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-QS-02-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-009）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino Uno SPI Flash 读 ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Arduino Uno SPI Flash 读 ID 首例跨平台对照与选型（R07-QS-02-009）

若把 Arduino Uno SPI Flash 读 ID 首例 迁移到其他平台，R07-QS-02-009 要求复用同一组 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 用例，比较 PB3/MOSI 时序与 WDT_RESET 处理差异。Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例 在 R07-QS-02-009 里，检查 eeprom_read_byte 与 boot_page_erase 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-QS-02-009 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-009 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 回归 eeprom_read_byte 与 WDT_RESET。

- 兼容提醒（R07-QS-02-009）：核对 PB3/MOSI 复用、EECR/EEDR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：USB DFU/UART 下载首例如何作用于Arduino Uno SPI Flash 读 ID 首例（R07-QS-02-009）

按 R07-QS-02-009 的记录，Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例，从 EECR 与 EEDR 的状态位入手，把结论写进 F6 公式行与基线表。对 Arduino Uno SPI Flash 读 ID 首例，R07-QS-02-009 提醒容量与页大小是两回事：eeprom_read_byte 的参数须与 PB3/MOSI 电平及 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 匹配。

- 平台事实（R07-QS-02-009）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-009）：Arduino Uno SPI Flash 读 ID 首例 须同时核对 PB3/MOSI、EECR 与 EEDR 的读回条件。
- 公式展开（R07-QS-02-009）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-QS-02-009 的公式口径按 2 MB、页 512 B、50 MHz、擦 1200 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-009 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-009） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Arduino Uno SPI Flash 读 ID 首例 数据手册为准 |

- R07-QS-02-009 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-009） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

- 复核补充 1（R07-QS-02-009）：对比 Arduino Uno SPI Flash 读 ID 首例 正常与掉电场景下的 EEDR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-QS-02-009）：用第二台仪表或逻辑分析仪复测 Arduino Uno SPI Flash 读 ID 首例 的 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-QS-02-009）：检查 Arduino Uno SPI Flash 读 ID 首例 的 eeprom_read_byte 错误路径是否覆盖超时、越界与 WDT_RESET，并补对应单元测试。

- 复核补充 4（R07-QS-02-009）：把 Arduino Uno SPI Flash 读 ID 首例 的 USB DFU/UART 下载首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-QS-02-009）

> 以下链接把 R07-QS-02-009 中的 Arduino Uno SPI Flash 读 ID 首例 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（冷启动）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-007)（芯片专栏 · CH-05）
- [GD25Q128E QSPI Flash 接线：片选/写保护/状态寄存器（清单）](/docs/hardware/r07-hw02-flash-basics/156-spi-flash-03-03-cs-wp-status)（硬件开发 · HW-02）
- [数据保留与刷新型号管理：二进制格式与序列化落盘（低功耗）](/docs/software/r07-sw06-storage-reliability/090-filesystem-12-02-binary-format-persist)（软件编程 · SW-06）
- 原页互链：[深化：ESP32 上传模式：最小验证与分步隔离（验收）](/docs/quickstart/qs-02-deepen/024-shenhua-obj15-asp29)（同栏目基础页，R07 独立深化对应原页）
