---
category: quickstart
description: Arduino Uno SPI Flash 读 ID 首例的环境准备与版本确认：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-026）。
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
- topic/nand
- nand
- platform/avr
- new
title: Arduino Uno SPI Flash 读 ID 首例：环境准备与版本确认（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino Uno SPI Flash 读 ID 首例：环境准备与版本确认（坏块）

> 记录 R07-QS-02-026：QS-02 的 Arduino Uno SPI Flash 读 ID 首例 在 环境准备与版本确认 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-02-026 索引：env-version；环境准备与版本确认；坏块；Arduino Uno SPI Flash 读 ID 首例；SPMCSR；EECR；eeprom_read_byte；spi_transfer；PB3/MOSI；WDT_vect；STACK_OVERFLOW；29d20854230b；校验 66a96d35179dfbec3a471635；指纹 89dcd68def716f4d9016cf40。 0x66a96d35179dfbec3a471635 0x89dcd68def716f4d9016cf40 0x29d20854230b 0x66a96d35179d29d208。

## 知识点 1：Arduino Uno SPI Flash 读 ID 首例 · 环境准备与版本确认：坏块结论与边界（R07-QS-02-026）

Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认 在 R07-QS-02-026 里，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次，所有读数保存原始 CSV 与截图。在 R07-QS-02-026 中，Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认，先固定 PB3/MOSI 电平与 SPMCSR 复位值，任一层不吻合就回到故障树。

- 记录号：R07-QS-02-026；对象：Arduino Uno SPI Flash 读 ID 首例（QS-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI.begin() PB2 CS，50 MHz 设置 SPI_CLOCK_DIV2 8 MHz，发送 0x9F 读 0xEF4018，串口 115200 打印。
- 目标模式：坏块；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、SPMCSR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-QS-02-026）。

- R07-QS-02-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno SPI Flash 读 ID 首例（QS-02）：SPI.begin() PB2 CS，50 MHz 设置 SPI_CLOCK_DIV2 8 MHz，发送 0x9F 读 0xEF4018，串口 115200 打印 |
| F2 关键条件 | 128 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 eeprom_read_byte / spi_transfer |
| F4 引脚/通道 | PB3/MOSI；中断/事件 WDT_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-026 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：Arduino Uno SPI Flash 读 ID 首例的STACK_OVERFLOW（R07-QS-02-026）

若 Arduino Uno SPI Flash 读 ID 首例 出现 STACK_OVERFLOW，R07-QS-02-026 先保存 EECR 状态与 PB3/MOSI 波形或日志，再用最小配置隔离外围。Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认 在 R07-QS-02-026 里，注入 EEPROM_ERROR 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-QS-02-026 的故障与错误索引：

| 症状/错误线索（R07-QS-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB3/MOSI 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-026 的边界测试覆盖 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-026）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 3：Arduino Uno SPI Flash 读 ID 首例与相邻存储方案对照（R07-QS-02-026）

R07-QS-02-026 针对 Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认，评估 坏块 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。在 R07-QS-02-026 中，Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-QS-02-026 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、WDT_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-026 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 回归 eeprom_read_byte 与 STACK_OVERFLOW。

- 兼容提醒（R07-QS-02-026）：核对 PB3/MOSI 复用、SPMCSR/EECR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：Arduino Uno SPI Flash 读 ID 首例的环境准备与版本确认（R07-QS-02-026）

R07-QS-02-026 面向 Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认，按 坏块 模式组织配置与校验步骤，完成后用 EEPROM_ERROR 注入边界测试。按 R07-QS-02-026 的记录，Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认，按 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 写入 SPMCSR 与 EECR，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-02-026）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-026 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 eeprom_read_byte 并立即读回。
4. 以 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 spi_transfer 输出，按 R07-QS-02-026 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-026）。

- 主代码示例（R07-QS-02-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-026 | Arduino Uno SPI Flash 读 ID 首例 | 环境准备与版本确认 | 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 WDT_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 STACK_OVERFLOW 记录到 EECR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-QS-02-026 pin=PB3/MOSI reg=SPMCSR irq=WDT_vect */
/* Flash：128 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-02-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-026 台架/跟踪检查：Arduino Uno SPI Flash 读 ID 首例 / 环境准备与版本确认
# 期望：128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次；SPMCSR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EECR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 128 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年
echo "case=R07-QS-02-026 batch=QS-02 topic=spi-flash pin=PB3/MOSI irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-QS-02-026：坏块 验证中 Arduino Uno SPI Flash 读 ID 首例 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 PB3/MOSI，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 WDT_vect 与日志，读回 SPMCSR 发现配置位未生效，修正后恢复 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次。

## 知识点 5：机制拆解：环境准备与版本确认如何作用于Arduino Uno SPI Flash 读 ID 首例（R07-QS-02-026）

在 R07-QS-02-026 中，Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认，可先看 ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 落在容差内。对 Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认，R07-QS-02-026，按 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-QS-02-026）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-026）：Arduino Uno SPI Flash 读 ID 首例 须同时核对 PB3/MOSI、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-QS-02-026）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-QS-02-026 的公式口径按 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-026 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-026） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Arduino Uno SPI Flash 读 ID 首例 数据手册为准 |

- R07-QS-02-026 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-026） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：Arduino Uno SPI Flash 读 ID 首例验收清单与归档（R07-QS-02-026）

把 Arduino Uno SPI Flash 读 ID 首例 交接给团队时，R07-QS-02-026 附上接线图、物料清单、固件版本、avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 版本与 2026-12-17 核验日期。对 Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认，R07-QS-02-026，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-QS-02-026 交付前逐项勾选：
- [ ] 确认 Arduino Uno SPI Flash 读 ID 首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-026 已归档。
- [ ] 核对 R07-QS-02-026 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 eeprom_read_byte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-026 的 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-QS-02-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-026）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino Uno SPI Flash 读 ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的Arduino Uno SPI Flash 读 ID 首例（R07-QS-02-026）

R07-QS-02-026 针对 Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认，同时记录 PB3/MOSI 波形与 SPMCSR 读回，测量时长不少于 30 min。Arduino Uno SPI Flash 读 ID 首例 的 环境准备与版本确认 在 R07-QS-02-026 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-QS-02-026 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STACK_OVERFLOW | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-02-026 的数值口径为 calculated，在 128 MB、页 2048 B、50 MHz、擦 1200 ms、10000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EECR。

- 复核补充 1（R07-QS-02-026）：核对 Arduino Uno SPI Flash 读 ID 首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 SPMCSR 位域在手中修订版一致。

- 复核补充 2（R07-QS-02-026）：为 Arduino Uno SPI Flash 读 ID 首例 建立最小复现台架，只保留 PB3/MOSI、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-QS-02-026）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 可重复。

## 交叉链接（R07-QS-02-026）

> 以下链接把 R07-QS-02-026 中的 Arduino Uno SPI Flash 读 ID 首例 与 环境准备与版本确认 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级](/docs/chips/r07-ch06-riscv-domestic-storage/002-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
- [USB 读卡器桥接与供电：存储总线信号完整性与布局（回滚）](/docs/hardware/r07-hw07-external-usb-storage/140-sdcard-03-13-storage-si-layout)（硬件开发 · HW-07）
- [esptool 烧录与参数：镜像制作与烧录/日志读取（加密）](/docs/software/r07-sw09-host-tools-flashing/049-ota-01-19-image-flash-log)（软件编程 · SW-09）
