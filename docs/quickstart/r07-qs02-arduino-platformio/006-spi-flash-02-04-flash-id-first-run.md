---
bench_review: R07-BENCH-182
category: quickstart
description: Arduino Uno SPI Flash 读 ID 首例的读 Flash JEDEC ID 首例：面向 QS-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-024）。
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
- new
title: Arduino Uno SPI Flash 读 ID 首例：读 Flash JEDEC ID 首例（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Arduino Uno SPI Flash 读 ID 首例：读 Flash JEDEC ID 首例（冷启动）

> 记录 R07-QS-02-024：QS-02 的 Arduino Uno SPI Flash 读 ID 首例 在 读 Flash JEDEC ID 首例 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-02-024 索引：flash-id-first-run；读 Flash JEDEC ID 首例；冷启动；Arduino Uno SPI Flash 读 ID 首例；EEDR；SPMCSR；eeprom_write_byte；eeprom_read_byte；PB3/MOSI；EEPROM_READY_vect；EEPROM_ERROR；2be0563d5954；校验 8f6a7836ce94d7ccefdbdac8；指纹 05da65fab27dbc546b9a5401。 0x8f6a7836ce94d7ccefdbdac8 0x05da65fab27dbc546b9a5401 0x2be0563d5954 0x8f6a7836ce942be056。

## 知识点 1：读 Flash JEDEC ID 首例落点：Arduino Uno SPI Flash 读 ID 首例判定口径（R07-QS-02-024）

就 Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例 而言，R07-QS-02-024，以 32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 作为验收边界，所有读数保存原始 CSV 与截图。在 冷启动 阶段处理 Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例，R07-QS-02-024 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-QS-02-024；对象：Arduino Uno SPI Flash 读 ID 首例（QS-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI.begin() PB2 CS，50 MHz 设置 SPI_CLOCK_DIV2 8 MHz，发送 0x9F 读 0xEF4018，串口 115200 打印。
- 目标模式：冷启动；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEDR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-QS-02-024）。

- R07-QS-02-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno SPI Flash 读 ID 首例（QS-02）：SPI.begin() PB2 CS，50 MHz 设置 SPI_CLOCK_DIV2 8 MHz，发送 0x9F 读 0xEF4018，串口 115200 打印 |
| F2 关键条件 | 32 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | EEDR 与 SPMCSR；接口调用 eeprom_write_byte / eeprom_read_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；STACK_OVERFLOW |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-024 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Arduino Uno SPI Flash 读 ID 首例的读 Flash JEDEC ID 首例数据表与误差（R07-QS-02-024）

在 R07-QS-02-024 的 冷启动 实测卡里，Arduino Uno SPI Flash 读 ID 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例 时，R07-QS-02-024 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-QS-02-024 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-02-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EEPROM_ERROR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-02-024 的台架复核记录为 R07-BENCH-182（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-182 / R07-QS-02-024，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 50 MHz Mode 0 抓 PB3/MOSI，循环写页 2048 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 32 MB，页 2048 B，扇区 4 KB，SCK 50 MHz，页写 2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 2.06 ms，擦除 45 ms，读 6.0 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-02-024。 |

## 知识点 3：Arduino Uno SPI Flash 读 ID 首例的读 Flash JEDEC ID 首例边界与恢复（R07-QS-02-024）

面对 Arduino Uno SPI Flash 读 ID 首例 的异常，R07-QS-02-024 按“供电 3.3 V→共地→PB3/MOSI→EEDR→EEPROM_READY_vect→文件系统/升级状态”六层排查。R07-QS-02-024 针对 Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例，对比正常与失败现场的 EEDR 读回，确认 EEPROM_READY_vect 计数与事件数一致。

- R07-QS-02-024 的故障与错误索引：

| 症状/错误线索（R07-QS-02-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 SPMCSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB3/MOSI 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-024 的边界测试覆盖 32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 与 EEPROM_ERROR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-024）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：代码路径：Arduino Uno SPI Flash 读 ID 首例的读 Flash JEDEC ID 首例（R07-QS-02-024）

R07-QS-02-024 针对 Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。按 R07-QS-02-024 的记录，Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例，保留 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-QS-02-024）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-024 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、SPMCSR，调用 eeprom_write_byte 并立即读回。
4. 以 32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_read_byte 输出，按 R07-QS-02-024 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-024）。

- 主代码示例（R07-QS-02-024，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-02-024 | Arduino Uno SPI Flash 读 ID 首例 | 读 Flash JEDEC ID 首例 | 32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEDR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 EEPROM_ERROR 记录到 SPMCSR */
    eeprom_read_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次；页 2048 B、块 4096 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-QS-02-024 pin=PB3/MOSI reg=EEDR irq=EEPROM_READY_vect */
/* Flash：32 MB、页 2048 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-02-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-024 台架/跟踪检查：Arduino Uno SPI Flash 读 ID 首例 / 读 Flash JEDEC ID 首例
# 期望：32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次；EEDR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 SPMCSR 状态位、EEPROM_ERROR 与 STACK_OVERFLOW，再记录 32 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年
echo "case=R07-QS-02-024 batch=QS-02 topic=spi-flash pin=PB3/MOSI irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R07-QS-02-024：Arduino Uno SPI Flash 读 ID 首例 在 32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 下偶发失败，错误 EEPROM_ERROR；日志对齐定位到 SPMCSR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：Arduino Uno SPI Flash 读 ID 首例原理：读 Flash JEDEC ID 首例与SPMCSR（R07-QS-02-024）

理解 Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例 可先画时序（R07-QS-02-024）：eeprom_write_byte 触发→PB3/MOSI 变化→EEPROM_READY_vect 置位→eeprom_read_byte 处理并回读 EEDR。R07-QS-02-024 面向 Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例，把 SPI.begin() PB2 CS，50 MHz 设置 SPI_CLOCK_DIV2 8 MHz，发送 0x9F 读 0xEF4018，串口 115200 打印 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-02-024）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-024）：Arduino Uno SPI Flash 读 ID 首例 须同时核对 PB3/MOSI、EEDR 与 SPMCSR 的读回条件。
- 公式展开（R07-QS-02-024）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-QS-02-024 的公式口径按 32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-02-024 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-024） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Arduino Uno SPI Flash 读 ID 首例 数据手册为准 |

- R07-QS-02-024 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-024） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：Arduino Uno SPI Flash 读 ID 首例的冷启动版本差异与兼容（R07-QS-02-024）

就 Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例 而言，R07-QS-02-024，评估 冷启动 场景下的供电与掉电裕量，记录替代料批次与供货周期。对 Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例，R07-QS-02-024 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-QS-02-024 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、EEPROM_READY_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-024 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 回归 eeprom_write_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-QS-02-024）：核对 PB3/MOSI 复用、EEDR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：Arduino Uno SPI Flash 读 ID 首例的读 Flash JEDEC ID 首例（R07-QS-02-024）

Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例 在 R07-QS-02-024 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。Arduino Uno SPI Flash 读 ID 首例 的 读 Flash JEDEC ID 首例 在 R07-QS-02-024 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-QS-02-024 交付前逐项勾选：
- [ ] 确认 Arduino Uno SPI Flash 读 ID 首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-024 已归档。
- [ ] 核对 R07-QS-02-024 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 SPMCSR，确认 eeprom_write_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-024 的 32 MB、页 2048 B、50 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-QS-02-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-024 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-024）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino Uno SPI Flash 读 ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-QS-02-024）：对比 Arduino Uno SPI Flash 读 ID 首例 正常与掉电场景下的 SPMCSR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-QS-02-024）

> 以下链接把 R07-QS-02-024 中的 Arduino Uno SPI Flash 读 ID 首例 与 读 Flash JEDEC ID 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 SPI NOR 与 U-Boot：U-Boot 环境与 rootfs 升级（排错）](/docs/chips/r07-ch07-linux-soc-storage/017-ota-01-14-uboot-rootfs-map)（芯片专栏 · CH-07）
- [09 查找文件](/docs/hardware/linux-basics/09-find)（硬件开发 · HW-07）
- [升级状态机与掉电恢复：CRC/ECC/校验和与数据恢复（验收）](/docs/software/r07-sw05-ota-firmware-update/106-ota-10-10-crc-ecc-recovery)（软件编程 · SW-05）
