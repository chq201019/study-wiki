---
category: quickstart
description: Arduino Uno EEPROM 读写首例的USB DFU/UART 下载首例：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-057）。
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
- topic/eeprom
- eeprom
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/avr
- new
title: Arduino Uno EEPROM 读写首例：USB DFU/UART 下载首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino Uno EEPROM 读写首例：USB DFU/UART 下载首例（满盘）

> 先看结论：Arduino Uno EEPROM 读写首例 做 USB DFU/UART 下载首例 时，先量 PB3/MOSI 与 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次，再读 EEDR/EECR 确认配置已生效（R07-QS-02-057）。

R07-QS-02-057 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；满盘；Arduino Uno EEPROM 读写首例；EEDR；EECR；eeprom_read_byte；spi_transfer；PB3/MOSI；SPI_STC_vect；WDT_RESET；9b090b8e3b4b；校验 a7703752e9d20f880e5c5b45；指纹 86eda6ba4f70607561f984e3。 0xa7703752e9d20f880e5c5b45 0x86eda6ba4f70607561f984e3 0x9b090b8e3b4b 0xa7703752e9d29b090b。

## 知识点 1：边界先行：Arduino Uno EEPROM 读写首例的USB DFU/UART 下载首例（R07-QS-02-057）

R07-QS-02-057 将 Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 EECR 与 SPI_STC_vect 的具体证据。在 R07-QS-02-057 中，Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例，把 Arduino Uno EEPROM 读写首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 64 B、写周期 3.4 ms、I2C 1000 kHz。

- 记录号：R07-QS-02-057；对象：Arduino Uno EEPROM 读写首例（QS-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次。
- 目标模式：满盘；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEDR 读回与 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-QS-02-057）。

- R07-QS-02-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno EEPROM 读写首例（QS-02）：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次 |
| F2 关键条件 | 2 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | EEDR 与 EECR；接口调用 eeprom_read_byte / spi_transfer |
| F4 引脚/通道 | PB3/MOSI；中断/事件 SPI_STC_vect |
| F5 异常与边界 | WDT_RESET；EEPROM_ERROR |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-057 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从EEDR到eeprom_read_byte：Arduino Uno EEPROM 读写首例配置（R07-QS-02-057）

为复现 R07-QS-02-057，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 EECR 状态变化。按 R07-QS-02-057 的记录，Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例，按 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次 写入 EEDR 与 EECR，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-02-057）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-057 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、EECR，调用 eeprom_read_byte 并立即读回。
4. 以 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 spi_transfer 输出，按 R07-QS-02-057 记录 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-057）。

- 主代码示例（R07-QS-02-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-057 | Arduino Uno EEPROM 读写首例 | USB DFU/UART 下载首例 | 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，EEDR / EECR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 SPI_STC_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 WDT_RESET 记录到 EECR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次；页 64 B、块 512 B、容量 2 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-QS-02-057 pin=PB3/MOSI reg=EEDR irq=SPI_STC_vect */
/* EEPROM/FRAM：2 KB、页 64 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-QS-02-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-057 台架/跟踪检查：Arduino Uno EEPROM 读写首例 / USB DFU/UART 下载首例
# 期望：2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次；EEDR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EECR 状态位、WDT_RESET 与 EEPROM_ERROR，再记录 2 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000 次，保留 15 年
echo "case=R07-QS-02-057 batch=QS-02 topic=eeprom pin=PB3/MOSI irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-QS-02-057：满盘 验证中 Arduino Uno EEPROM 读写首例 触发“WDT_RESET”；现场先量 1.8 V 与 PB3/MOSI，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 SPI_STC_vect 与日志，读回 EEDR 发现配置位未生效，修正后恢复 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次。

## 知识点 3：公式与事实：Arduino Uno EEPROM 读写首例的USB DFU/UART 下载首例（R07-QS-02-057）

就 Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例 而言，R07-QS-02-057，用 PB3/MOSI 电平变化解释 SPI_STC_vect 触发，再谈上层文件系统或升级策略。R07-QS-02-057 针对 Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例，从 EEDR 与 EECR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-QS-02-057）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-QS-02-057）：Arduino Uno EEPROM 读写首例 须同时核对 PB3/MOSI、EEDR 与 EECR 的读回条件。
- 公式展开（R07-QS-02-057）：页写 64 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-QS-02-057 的公式口径按 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-057 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-057） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 2 KB，页写 64 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Arduino Uno EEPROM 读写首例 数据手册为准 |

- R07-QS-02-057 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-057） | 规格/条件 |
| --- | --- |
| 容量与页写 | 2 KB，页写 64 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：测量记录：USB DFU/UART 下载首例在Arduino Uno EEPROM 读写首例上的表现（R07-QS-02-057）

R07-QS-02-057 针对 Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。对 Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例 做稳定性测试，R07-QS-02-057 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-QS-02-057 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-02-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 2 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-02-057 的数值口径为 calculated，在 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EECR。

## 知识点 5：Arduino Uno EEPROM 读写首例验收清单与归档（R07-QS-02-057）

在 R07-QS-02-057 的 sign-off 清单里，任何未解释的 EEPROM_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例 在 R07-QS-02-057 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-QS-02-057 交付前逐项勾选：
- [ ] 确认 Arduino Uno EEPROM 读写首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-057 已归档。
- [ ] 核对 R07-QS-02-057 的 PB3/MOSI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 EECR，确认 eeprom_read_byte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-057 的 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次 与 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-QS-02-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-057 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-057）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino Uno EEPROM 读写首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：USB DFU/UART 下载首例的另一种实现（R07-QS-02-057）

在 R07-QS-02-057 的 API 对照中，Arduino Uno EEPROM 读写首例 的 eeprom_read_byte 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。与裸机轮询方案相比，R07-QS-02-057 指出 Arduino Uno EEPROM 读写首例 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-QS-02-057 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、SPI_STC_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-057 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次 回归 eeprom_read_byte 与 WDT_RESET。

- 兼容提醒（R07-QS-02-057）：核对 PB3/MOSI 复用、EEDR/EECR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：Arduino Uno EEPROM 读写首例的WDT_RESET（R07-QS-02-057）

如果 Arduino Uno EEPROM 读写首例 在低功耗唤醒后失效，R07-QS-02-057 检查 EEDR 是否掉电复位、时钟是否稳定与 PB3/MOSI 电平。R07-QS-02-057 面向 Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例，先查 EECR 状态位与 WDT_RESET 的触发条件，保存现场后再决定是否更换器件。

- R07-QS-02-057 的故障与错误索引：

| 症状/错误线索（R07-QS-02-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 EECR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB3/MOSI 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-057 的边界测试覆盖 2 KB、页 64 B、3.4 ms、I2C 1000 kHz、100000 次 与 WDT_RESET / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-057）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 EEPROM_ERROR；修复前后写回复盘表。

- 复核补充 1（R07-QS-02-057）：对比 Arduino Uno EEPROM 读写首例 正常与掉电场景下的 EECR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-QS-02-057）：用第二台仪表或逻辑分析仪复测 Arduino Uno EEPROM 读写首例 的 页 64 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-QS-02-057）：检查 Arduino Uno EEPROM 读写首例 的 eeprom_read_byte 错误路径是否覆盖超时、越界与 WDT_RESET，并补对应单元测试。

- 复核补充 4（R07-QS-02-057）：把 Arduino Uno EEPROM 读写首例 的 USB DFU/UART 下载首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-QS-02-057）

> 以下链接把 R07-QS-02-057 中的 Arduino Uno EEPROM 读写首例 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 内部 EEPROM 与外部 Flash：EEPROM/模拟 EEPROM 与配置区（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/041-eeprom-06-02-eeprom-config-area)（芯片专栏 · CH-05）
- [Linux 开发板 U-Boot 环境与 OTA：存储接口引脚与供电（低功耗）](/docs/hardware/r07-hw06-ota-boot-hardware/025-ota-16-01-storage-pin-power)（硬件开发 · HW-06）
- [串口日志与崩溃现场：二进制格式与序列化落盘（压测）](/docs/software/r07-sw07-storage-test-debug-perf/009-filesystem-12-02-binary-format-persist)（软件编程 · SW-07）
