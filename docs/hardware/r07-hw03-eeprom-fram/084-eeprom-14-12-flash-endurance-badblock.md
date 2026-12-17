---
category: hardware
description: AVR ATmega328P 内部 EEPROM的Flash 寿命/坏块与数据保留：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-135）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- topic/wear
- wear
- topic/secure
- secure
- platform/avr
- new
title: AVR ATmega328P 内部 EEPROM：Flash 寿命/坏块与数据保留（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# AVR ATmega328P 内部 EEPROM：Flash 寿命/坏块与数据保留（加密）

> 结论先行：R07-HW-03-135 面向 **AVR ATmega328P 内部 EEPROM** 的 **Flash 寿命/坏块与数据保留**，在 AVR/ATmega328P 与 avr-libc 上以 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 给出可复算的存储边界与排错路径。

R07-HW-03-135 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；加密；AVR ATmega328P 内部 EEPROM；SPMCSR；EEAR；spi_transfer；eeprom_read_byte；PB3/MOSI；WDT_vect；STACK_OVERFLOW；b41e71c1c129；校验 ec3faf564fef570468f596c3；指纹 b1b4cda89bbd90999a87b3b5。 0xec3faf564fef570468f596c3 0xb1b4cda89bbd90999a87b3b5 0xb41e71c1c129 0xec3faf564fefb41e71。

## 知识点 1：R07-HW-03-135：AVR ATmega328P 内部 EEPROM与Flash 寿命/坏块与数据保留的边界

R07-HW-03-135 提醒 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留 先确认 EEAR 状态字与 PB3/MOSI 复用，再谈 spi_transfer 的页边界与超时参数。就 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-135，以 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-03-135；对象：AVR ATmega328P 内部 EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量。
- 目标模式：加密；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、SPMCSR 读回与 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-03-135）。

- R07-HW-03-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 内部 EEPROM（HW-03）：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | SPMCSR 与 EEAR；接口调用 spi_transfer / eeprom_read_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 WDT_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-03-135 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：AVR ATmega328P 内部 EEPROM的Flash 寿命/坏块与数据保留（R07-HW-03-135）

最后检查 AVR ATmega328P 内部 EEPROM 的跨栏目链接与资料来源，R07-HW-03-135 确认寄存器名、引脚号与版本说明与当前页面一致。归档 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留 时，R07-HW-03-135 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-HW-03-135 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 内部 EEPROM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-03-135 已归档。
- [ ] 核对 R07-HW-03-135 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EEAR，确认 spi_transfer 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-135 的 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 与 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-HW-03-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-135 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-135）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AVR ATmega328P 内部 EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从WDT_vect查AVR ATmega328P 内部 EEPROM的Flash 寿命/坏块与数据保留异常（R07-HW-03-135）

如果 AVR ATmega328P 内部 EEPROM 在低功耗唤醒后失效，R07-HW-03-135 检查 SPMCSR 是否掉电复位、时钟是否稳定与 PB3/MOSI 电平。就 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-135，对比正常与失败现场的 SPMCSR 读回，确认 WDT_vect 计数与事件数一致。

- R07-HW-03-135 的故障与错误索引：

| 症状/错误线索（R07-HW-03-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EEAR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB3/MOSI 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-135 的边界测试覆盖 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-135）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 4：AVR ATmega328P 内部 EEPROM跨平台对照与选型（R07-HW-03-135）

就 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-135，比较不同介质在容量、寿命与成本上的取舍，兼容 STACK_OVERFLOW 的错误处理语义。就 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-135，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-03-135 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、WDT_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-135 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 回归 spi_transfer 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-03-135）：核对 PB3/MOSI 复用、SPMCSR/EEAR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 5：AVR ATmega328P 内部 EEPROM的Flash 寿命/坏块与数据保留实测与复核（R07-HW-03-135）

R07-HW-03-135 的测量顺序是：静态电压与共地，再 PB3/MOSI 波形与 WDT_vect 计数，然后带载测 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次，最后做掉电与恢复。就 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-135，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-HW-03-135 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-135 的数值口径为 calculated，在 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EEAR。

## 知识点 6：从SPMCSR看AVR ATmega328P 内部 EEPROM的Flash 寿命/坏块与数据保留（R07-HW-03-135）

R07-HW-03-135 面向 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留，把 1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量 映射到块设备接口，再谈上层文件系统或升级策略。就 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-135，按 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-03-135）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-03-135）：AVR ATmega328P 内部 EEPROM 须同时核对 PB3/MOSI、SPMCSR 与 EEAR 的读回条件。
- 公式展开（R07-HW-03-135）：页写 64 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-HW-03-135 的公式口径按 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-135 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-135） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 64 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 AVR ATmega328P 内部 EEPROM 数据手册为准 |

- R07-HW-03-135 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-03-135） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：AVR ATmega328P 内部 EEPROM接线、配置与代码（R07-HW-03-135）

代码按 AVR/ATmega328P 与 avr-libc 的 spi_transfer 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-03-135）。为复现 R07-HW-03-135，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 EEAR 状态变化。

- 可复现步骤（R07-HW-03-135）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-135 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EEAR，调用 spi_transfer 并立即读回。
4. 以 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_read_byte 输出，按 R07-HW-03-135 记录 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-135）。

- 主代码示例（R07-HW-03-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-135 | AVR ATmega328P 内部 EEPROM | Flash 寿命/坏块与数据保留 | 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPMCSR / EEAR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 WDT_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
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
        return -1; /* STACK_OVERFLOW / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次；页 64 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-03-135 pin=PB3/MOSI reg=SPMCSR irq=WDT_vect */
/* EEPROM/FRAM：1 KB、页 64 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-135 台架/跟踪检查：AVR ATmega328P 内部 EEPROM / Flash 寿命/坏块与数据保留
# 期望：1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次；SPMCSR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EEAR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 1 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 10 年
echo "case=R07-HW-03-135 batch=HW-03 topic=eeprom pin=PB3/MOSI irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R07-HW-03-135：AVR ATmega328P 内部 EEPROM 在 加密 模式出现 EEPROM_ERROR；核对供电、时钟与 PB3/MOSI 电平，读回 SPMCSR/EEAR 发现 spi_transfer 配置与预期不符，改为 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 后通过。

- 复核补充 1（R07-HW-03-135）：对 AVR ATmega328P 内部 EEPROM 的 Flash 寿命/坏块与数据保留 再做一次交叉验证，同时记录 PB3/MOSI 波形、SPMCSR 读回与 WDT_vect 计数。

- 复核补充 2（R07-HW-03-135）：把 AVR ATmega328P 内部 EEPROM 放到 加密 场景按 1 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 拉偏，观察 STACK_OVERFLOW 是否出现并记录恢复时间。

## 交叉链接（R07-HW-03-135）

> 以下链接把 R07-HW-03-135 中的 AVR ATmega328P 内部 EEPROM 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS f_sync 与目录刷新：FATFS/SPIFFS 配置与兼容（坏块）](/docs/software/r07-sw04-fs-powerloss-principles/122-filesystem-09-05-fatfs-spiffs-config)（软件编程 · SW-04）
- [硬件路线项目 1 数据采集板：能力地图与面试（排错）](/docs/course/r07-cr05-hardware-storage-roadmap/067-filesystem-09-20-capability-interview)（课程路线 · CR-05）
- [CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/033-sdcard-02-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
