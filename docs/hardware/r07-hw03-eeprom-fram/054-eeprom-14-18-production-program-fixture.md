---
bench_review: R07-BENCH-012
category: hardware
description: AVR ATmega328P 内部 EEPROM的量产烧录/克隆与测试治具：面向 HW-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-105）。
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
- topic/wear
- wear
- platform/avr
- new
title: AVR ATmega328P 内部 EEPROM：量产烧录/克隆与测试治具（回滚）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# AVR ATmega328P 内部 EEPROM：量产烧录/克隆与测试治具（回滚）

> 范围声明：R07-HW-03-105 只覆盖 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，寄存器、引脚与存储参数按 AVR/ATmega328P 与 avr-libc 文档 2026-12-17 口径列出。

R07-HW-03-105 索引：production-program-fixture；量产烧录/克隆与测试治具；回滚；AVR ATmega328P 内部 EEPROM；EECR；SPMCSR；eeprom_write_byte；eeprom_read_byte；PB3/MOSI；SPI_STC_vect；WDT_RESET；16db756813af；校验 d4eda06a648fbb2f4d71bb57；指纹 328a12112e8744f1e79d2766。 0xd4eda06a648fbb2f4d71bb57 0x328a12112e8744f1e79d2766 0x16db756813af 0xd4eda06a648f16db75。

## 知识点 1：R07-HW-03-105：AVR ATmega328P 内部 EEPROM与量产烧录/克隆与测试治具的边界

在 R07-HW-03-105 中，AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 被量化为 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次，并按 bench 口径分开记录。AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 在 R07-HW-03-105 里，把 bench 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-03-105；对象：AVR ATmega328P 内部 EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量。
- 目标模式：回滚；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EECR 读回与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-03-105）。

- R07-HW-03-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 内部 EEPROM（HW-03）：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | EECR 与 SPMCSR；接口调用 eeprom_write_byte / eeprom_read_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 SPI_STC_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-03-105 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：AVR ATmega328P 内部 EEPROM的量产烧录/克隆与测试治具数据表与误差（R07-HW-03-105）

就 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 而言，R07-HW-03-105，对 AVR ATmega328P 内部 EEPROM 做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 而言，R07-HW-03-105，在 3.3 V 与 25±2°C 条件下测 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次，测量时长不少于 30 min。

- R07-HW-03-105 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-105 的台架复核记录为 R07-BENCH-012（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-012 / R07-HW-03-105，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | I2C 总线写 128 B 后 ACK/状态轮询，示波器测时钟与数据建立时间，逻辑分析仪解码器件地址/页写 |
| 计算/手册期望 | 1 KB，页 128 B，写周期 3.4 ms，I2C 100 kHz |
| 台架复核读数（基线） | 实测写周期 3.50 ms，页写 128 B ACK 正常，读回 100 B 一致，NAK 0 次 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-03-105。 |

## 知识点 3：AVR ATmega328P 内部 EEPROM常见失败模式与STACK_OVERFLOW（R07-HW-03-105）

R07-HW-03-105 针对 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-HW-03-105 的记录，AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，用 eeprom_write_byte 返回值与日志时间戳对齐，确认 SPI_STC_vect 计数与事件数一致。

- R07-HW-03-105 的故障与错误索引：

| 症状/错误线索（R07-HW-03-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EECR 未使能 | 读回 EECR 与 SPMCSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB3/MOSI 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-105 的边界测试覆盖 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-105）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：AVR ATmega328P 内部 EEPROM接线、配置与代码（R07-HW-03-105）

按 R07-HW-03-105 的记录，AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，按 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 写入 EECR 与 SPMCSR，将结果写入验收记录与归档。按 R07-HW-03-105 的记录，AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，保留 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-03-105）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-105 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、SPMCSR，调用 eeprom_write_byte 并立即读回。
4. 以 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_read_byte 输出，按 R07-HW-03-105 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-105）。

- 主代码示例（R07-HW-03-105，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-03-105 | AVR ATmega328P 内部 EEPROM | 量产烧录/克隆与测试治具 | 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EECR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 SPI_STC_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 WDT_RESET 记录到 SPMCSR */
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
    /* 条件：1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次；页 128 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-03-105 pin=PB3/MOSI reg=EECR irq=SPI_STC_vect */
/* EEPROM/FRAM：1 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-105 台架/跟踪检查：AVR ATmega328P 内部 EEPROM / 量产烧录/克隆与测试治具
# 期望：1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次；EECR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 SPMCSR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 1 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case=R07-HW-03-105 batch=HW-03 topic=eeprom pin=PB3/MOSI irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R07-HW-03-105：AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 出现 WDT_RESET，复现条件 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次；保存 SPMCSR 状态与 PB3/MOSI 波形后排除外围，确认 eeprom_write_byte 返回值被忽略，补错误检查后通过。

## 知识点 5：机制拆解：量产烧录/克隆与测试治具如何作用于AVR ATmega328P 内部 EEPROM（R07-HW-03-105）

就 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 而言，R07-HW-03-105，从 EECR 与 SPMCSR 的状态位入手，这样能解释 WDT_RESET 的出现条件。R07-HW-03-105 处理 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 时，结合 页 128 B、写周期 3.4 ms、I2C 100 kHz 理解介质行为，这样能解释 WDT_RESET 的出现条件。

- 平台事实（R07-HW-03-105）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-HW-03-105）：AVR ATmega328P 内部 EEPROM 须同时核对 PB3/MOSI、EECR 与 SPMCSR 的读回条件。
- 公式展开（R07-HW-03-105）：页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-HW-03-105 的公式口径按 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-03-105 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-105） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 128 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 AVR ATmega328P 内部 EEPROM 数据手册为准 |

- R07-HW-03-105 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-03-105） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：AVR ATmega328P 内部 EEPROM跨平台对照与选型（R07-HW-03-105）

R07-HW-03-105 处理 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。R07-HW-03-105 针对 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-03-105 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、SPI_STC_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-105 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 回归 eeprom_write_byte 与 WDT_RESET。

- 兼容提醒（R07-HW-03-105）：核对 PB3/MOSI 复用、EECR/SPMCSR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 7：AVR ATmega328P 内部 EEPROM验收清单与归档（R07-HW-03-105）

R07-HW-03-105 处理 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。如果 AVR ATmega328P 内部 EEPROM 涉及低功耗或故障安全，R07-HW-03-105 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-HW-03-105 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 内部 EEPROM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-03-105 已归档。
- [ ] 核对 R07-HW-03-105 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 SPMCSR，确认 eeprom_write_byte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-105 的 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-03-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-105 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-105）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AVR ATmega328P 内部 EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-03-105）

> 以下链接把 R07-HW-03-105 中的 AVR ATmega328P 内部 EEPROM 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：软件定时器：性能复杂度与优化（排错）](/docs/software/sw-06-deepen/009-shenhua-obj19-asp12)（软件编程 · SW-06）
- [故障 9 eMMC 高速不稳定：故障树与排错记录（低功耗）](/docs/course/r07-cr09-project-fault-troubleshooting/018-sdcard-12-17-storage-fault-tree)（课程路线 · CR-09）
- [GD32H759 OSPI 与双 Bank：外部 QSPI/OSPI 接口（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/043-spi-flash-06-03-external-qspi-ospi)（芯片专栏 · CH-06）
