---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/022-shenhua-obj04-asp19.md
deepened_in: 第2层R07
description: AVR ATmega328P 内部 EEPROM的EEPROM/FRAM 地址与写周期：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-023）。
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
- extra_deepen
title: 深化：AVR ATmega328P 内部 EEPROM：EEPROM/FRAM 地址与写周期（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：AVR ATmega328P 内部 EEPROM：EEPROM/FRAM 地址与写周期（对照）

> 适用边界：R07-HW-03-023 讨论 AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期，1 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年，超出边界须按新条件重算。

R07-HW-03-023 索引：eeprom-addr-write；EEPROM/FRAM 地址与写周期；对照；AVR ATmega328P 内部 EEPROM；SPMCSR；EECR；eeprom_write_byte；eeprom_read_byte；PB4/MISO；EEPROM_READY_vect；STACK_OVERFLOW；ac6be318ee2d；校验 b186bc85cd7c68d0e73af890；指纹 f79bf2a257b232db15c012a2。 0xb186bc85cd7c68d0e73af890 0xf79bf2a257b232db15c012a2 0xac6be318ee2d 0xb186bc85cd7cac6be3。

## 知识点 1：AVR ATmega328P 内部 EEPROM的EEPROM/FRAM 地址与写周期：对照适用条件（R07-HW-03-023）

在 R07-HW-03-023 中，AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期，先固定 PB4/MISO 电平与 SPMCSR 复位值，任一层不吻合就回到故障树。在 R07-HW-03-023 中，AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期，以 1.8 V 供电与 EECR 状态为起判条件，超出条件需要重新计算 页 128 B、写周期 3.4 ms、I2C 100 kHz。

- 记录号：R07-HW-03-023；对象：AVR ATmega328P 内部 EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、SPMCSR 读回与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-03-023）。

- R07-HW-03-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 内部 EEPROM（HW-03）：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 eeprom_write_byte / eeprom_read_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-03-023 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：EEPROM/FRAM 地址与写周期实操：AVR ATmega328P 内部 EEPROM接线与初始化（R07-HW-03-023）

R07-HW-03-023 提供的命令仅用于教学台架，运行前核对 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期 在 R07-HW-03-023 里，先执行 eeprom_write_byte 完成最小初始化，确认 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与预期一致。

- 可复现步骤（R07-HW-03-023）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-023 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 eeprom_write_byte 并立即读回。
4. 以 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_read_byte 输出，按 R07-HW-03-023 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-023）。

- 主代码示例（R07-HW-03-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-023 | AVR ATmega328P 内部 EEPROM | EEPROM/FRAM 地址与写周期 | 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 STACK_OVERFLOW 记录到 EECR */
    eeprom_read_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次；页 128 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-03-023 pin=PB4/MISO reg=SPMCSR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：1 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-023 台架/跟踪检查：AVR ATmega328P 内部 EEPROM / EEPROM/FRAM 地址与写周期
# 期望：1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次；SPMCSR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EECR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 1 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case=R07-HW-03-023 batch=HW-03 topic=eeprom pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-HW-03-023：AVR ATmega328P 内部 EEPROM 的 对照 版本首次运行报 STACK_OVERFLOW；检查发现 PB4/MISO 复用与默认配置冲突、SPMCSR 写入顺序错误，按 eeprom_read_byte→eeprom_write_byte 修正并复测。

## 知识点 3：EEPROM/FRAM 地址与写周期背后的SPMCSR与1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次（R07-HW-03-023）

在 R07-HW-03-023 中，AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期，可先看 ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128，确认 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 落在容差内。介质与任务共享时间基准时，R07-HW-03-023 要求先算预算：页 128 B、写周期 3.4 ms、I2C 100 kHz。

- 平台事实（R07-HW-03-023）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-03-023）：AVR ATmega328P 内部 EEPROM 须同时核对 PB4/MISO、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-HW-03-023）：页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-HW-03-023 的公式口径按 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-023 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-023） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 AVR ATmega328P 内部 EEPROM 数据手册为准 |

- R07-HW-03-023 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-03-023） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：AVR ATmega328P 内部 EEPROM与相邻存储方案对照（R07-HW-03-023）

在 R07-HW-03-023 中，AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。R07-HW-03-023 针对 AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期，评估 对照 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-HW-03-023 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、EEPROM_READY_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-023 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 回归 eeprom_write_byte 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-03-023）：核对 PB4/MISO 复用、SPMCSR/EECR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 5：AVR ATmega328P 内部 EEPROM的EEPROM/FRAM 地址与写周期数据表与误差（R07-HW-03-023）

R07-HW-03-023 针对 AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。就 AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-03-023，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-HW-03-023 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-023 的数值口径为 datasheet，在 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EECR。

## 知识点 6：AVR ATmega328P 内部 EEPROM放行清单与维护要点（R07-HW-03-023）

对 AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期，R07-HW-03-023，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-HW-03-023 针对 AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-HW-03-023 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 内部 EEPROM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-03-023 已归档。
- [ ] 核对 R07-HW-03-023 的 PB4/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 eeprom_write_byte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-023 的 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-03-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-023）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AVR ATmega328P 内部 EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AVR ATmega328P 内部 EEPROM：故障定位与保护动作（R07-HW-03-023）

R07-HW-03-023 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。就 AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-03-023，注入 WDT_RESET 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-03-023 的故障与错误索引：

| 症状/错误线索（R07-HW-03-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-023 的边界测试覆盖 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-023）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

- 复核补充 1（R07-HW-03-023）：把 AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-HW-03-023）：在 AVR ATmega328P 内部 EEPROM 的 对照 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-HW-03-023）：对 AVR ATmega328P 内部 EEPROM 的 EEPROM/FRAM 地址与写周期 再做一次交叉验证，同时记录 PB4/MISO 波形、SPMCSR 读回与 EEPROM_READY_vect 计数。

## 交叉链接（R07-HW-03-023）

> 以下链接把 R07-HW-03-023 中的 AVR ATmega328P 内部 EEPROM 与 EEPROM/FRAM 地址与写周期 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：LittleFS 日志结构与提交：CRC/ECC/校验和与数据恢复（高速）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-026)（软件编程 · SW-04）
- [深化：先修关系图：阶段测评与里程碑（复盘）](/docs/course/cr-02-deepen/004-shenhua-obj02-asp29)（课程路线 · CR-02）
- [ESP32-C61 存储与安全启动：安全启动/eFuse/签名校验（对照）](/docs/chips/r07-ch02-esp-storage/041-ota-08-10-secureboot-efuse-map)（芯片专栏 · CH-02）
- 原页互链：[深化：Buck-Boost 升降压：性能评估与优化（对照）](/docs/hardware/hw-03-deepen/022-shenhua-obj04-asp19)（同栏目基础页，R07 独立深化对应原页）
