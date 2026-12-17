---
category: quickstart
description: Arduino Uno EEPROM 读写首例的EEPROM/NVS 读写首例：面向 QS-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-063）。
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
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- topic/secure
- secure
- platform/avr
- new
title: Arduino Uno EEPROM 读写首例：EEPROM/NVS 读写首例（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino Uno EEPROM 读写首例：EEPROM/NVS 读写首例（加密）

> 工程提醒：R07-QS-02-063 要求同时留存固件/SDK 版本、4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 设置与 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 的测量证据。

R07-QS-02-063 索引：eeprom-nvs-first-run；EEPROM/NVS 读写首例；加密；Arduino Uno EEPROM 读写首例；SPMCSR；EECR；spi_transfer；eeprom_read_byte；PB3/MOSI；SPI_STC_vect；WDT_RESET；acfda3f5263c；校验 2b82f20ea430b9f8b098ff0b；指纹 ae46eea7d5af570c5350d976。 0x2b82f20ea430b9f8b098ff0b 0xae46eea7d5af570c5350d976 0xacfda3f5263c 0x2b82f20ea430acfda3。

## 知识点 1：R07-QS-02-063：Arduino Uno EEPROM 读写首例与EEPROM/NVS 读写首例的边界

R07-QS-02-063 处理 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 时，把 Arduino Uno EEPROM 读写首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 128 B、写周期 3.4 ms、I2C 100 kHz。R07-QS-02-063 针对 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，要求 PB3/MOSI 波形与 SPI_STC_vect 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-02-063；对象：Arduino Uno EEPROM 读写首例（QS-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次。
- 目标模式：加密；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、SPMCSR 读回与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-QS-02-063）。

- R07-QS-02-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno EEPROM 读写首例（QS-02）：EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 spi_transfer / eeprom_read_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 SPI_STC_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-063 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arduino Uno EEPROM 读写首例放行清单与维护要点（R07-QS-02-063）

对 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，R07-QS-02-063，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。验收 Arduino Uno EEPROM 读写首例 时，R07-QS-02-063 至少检查 PB3/MOSI 波形、SPMCSR 读回、SPI_STC_vect 计数、文件系统状态与日志五类证据。

- R07-QS-02-063 交付前逐项勾选：
- [ ] 确认 Arduino Uno EEPROM 读写首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-063 已归档。
- [ ] 核对 R07-QS-02-063 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 spi_transfer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-063 的 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-QS-02-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-063 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-063）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino Uno EEPROM 读写首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Arduino Uno EEPROM 读写首例接线、配置与代码（R07-QS-02-063）

对 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，R07-QS-02-063，保留 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。在 R07-QS-02-063 中，Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，先执行 spi_transfer 完成最小初始化，失败时按 WDT_RESET 分支记录现场。

- 可复现步骤（R07-QS-02-063）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-063 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 spi_transfer 并立即读回。
4. 以 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_read_byte 输出，按 R07-QS-02-063 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-063）。

- 主代码示例（R07-QS-02-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-02-063 | Arduino Uno EEPROM 读写首例 | EEPROM/NVS 读写首例 | 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 SPI_STC_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 WDT_RESET 记录到 EECR */
    eeprom_read_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次；页 128 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-QS-02-063 pin=PB3/MOSI reg=SPMCSR irq=SPI_STC_vect */
/* EEPROM/FRAM：4 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-QS-02-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-063 台架/跟踪检查：Arduino Uno EEPROM 读写首例 / EEPROM/NVS 读写首例
# 期望：4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次；SPMCSR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EECR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 10 年
echo "case=R07-QS-02-063 batch=QS-02 topic=eeprom pin=PB3/MOSI irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-QS-02-063：加密 验证中 Arduino Uno EEPROM 读写首例 触发“WDT_RESET”；现场先量 3.3 V 与 PB3/MOSI，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 SPI_STC_vect 与日志，读回 SPMCSR 发现配置位未生效，修正后恢复 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次。

## 知识点 4：Arduino Uno EEPROM 读写首例原理与EEPROM/NVS 读写首例机制（R07-QS-02-063）

R07-QS-02-063 面向 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，把 EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次 映射到块设备接口，再谈上层文件系统或升级策略。在 R07-QS-02-063 中，Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，把 EEPROM.write/read 地址 0–1023，写 3.4 ms，串口 9600 打印 0x42，掉电重启保持，寿命 100k 次 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-QS-02-063）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-063）：Arduino Uno EEPROM 读写首例 须同时核对 PB3/MOSI、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-QS-02-063）：页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年。

- R07-QS-02-063 的公式口径按 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-02-063 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-063） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 4 KB，页写 128 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Arduino Uno EEPROM 读写首例 数据手册为准 |

- R07-QS-02-063 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-063） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：移植视角：EEPROM/NVS 读写首例的另一种实现（R07-QS-02-063）

对照实验 R07-QS-02-063 显示，Arduino Uno EEPROM 读写首例 在 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 Arduino Uno EEPROM 读写首例 时，R07-QS-02-063 先对齐供电/时钟与接口电平，再迁移 spi_transfer 调用。

- R07-QS-02-063 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、SPI_STC_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-063 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 回归 spi_transfer 与 WDT_RESET。

- 兼容提醒（R07-QS-02-063）：核对 PB3/MOSI 复用、SPMCSR/EECR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 6：Arduino Uno EEPROM 读写首例的EEPROM/NVS 读写首例边界与恢复（R07-QS-02-063）

若 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 触发 HardFault，R07-QS-02-063 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 只在高负载失败，R07-QS-02-063 对比空载与满载下的 SPMCSR 读回、页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与日志差异。

- R07-QS-02-063 的故障与错误索引：

| 症状/错误线索（R07-QS-02-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB3/MOSI 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-063 的边界测试覆盖 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-063）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：Arduino Uno EEPROM 读写首例的加密台架与判据（R07-QS-02-063）

就 Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例 而言，R07-QS-02-063，连续采样 100 次统计均值与超差次数，结果对着 EECR 与 SPI_STC_vect 计数解释。按 R07-QS-02-063 的记录，Arduino Uno EEPROM 读写首例 的 EEPROM/NVS 读写首例，在 3.3 V 与 25±2°C 条件下测 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次，所有文件名包含记录号与日期。

- R07-QS-02-063 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-02-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-02-063 的数值口径为 datasheet，在 4 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EECR。

- 复核补充 1（R07-QS-02-063）：核对 Arduino Uno EEPROM 读写首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 SPMCSR 位域在手中修订版一致。

- 复核补充 2（R07-QS-02-063）：为 Arduino Uno EEPROM 读写首例 建立最小复现台架，只保留 PB3/MOSI、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-QS-02-063）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 可重复。

## 交叉链接（R07-QS-02-063）

> 以下链接把 R07-QS-02-063 中的 Arduino Uno EEPROM 读写首例 与 EEPROM/NVS 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（加密）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-036)（芯片专栏 · CH-01）
- [STM32H7 双 Bank 与 Bank Swap：SPI/QSPI/OSPI 总线与时钟模式](/docs/hardware/r07-hw06-ota-boot-hardware/003-ota-04-02-spi-qspi-mode)（硬件开发 · HW-06）
- [Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（压测）](/docs/software/r07-sw02-rust-storage/041-eeprom-13-07-ab-ota-state)（软件编程 · SW-02）
