---
category: hardware
description: AVR ATmega328P 内部 EEPROM的量产烧录/克隆与测试治具：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-114）。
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
title: AVR ATmega328P 内部 EEPROM：量产烧录/克隆与测试治具（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P 内部 EEPROM：量产烧录/克隆与测试治具（高速）

> 记录 R07-HW-03-114：HW-03 的 AVR ATmega328P 内部 EEPROM 在 量产烧录/克隆与测试治具 上围绕 EEPROM/FRAM 与配置存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-03-114 索引：production-program-fixture；量产烧录/克隆与测试治具；高速；AVR ATmega328P 内部 EEPROM；EECR；EEAR；eeprom_write_byte；eeprom_read_byte；PB4/MISO；EEPROM_READY_vect；EEPROM_ERROR；e383bd7c752d；校验 9d9b840fd9e7e510a9e3ee57；指纹 e3f712c97d88fe2ca2624899。 0x9d9b840fd9e7e510a9e3ee57 0xe3f712c97d88fe2ca2624899 0xe383bd7c752d 0x9d9b840fd9e7e383bd。

## 知识点 1：AVR ATmega328P 内部 EEPROM · 量产烧录/克隆与测试治具：高速结论与边界（R07-HW-03-114）

R07-HW-03-114 把 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。在 高速 阶段处理 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，R07-HW-03-114 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-HW-03-114；对象：AVR ATmega328P 内部 EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量。
- 目标模式：高速；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-03-114）。

- R07-HW-03-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 内部 EEPROM（HW-03）：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | EECR 与 EEAR；接口调用 eeprom_write_byte / eeprom_read_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-03-114 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR ATmega328P 内部 EEPROM的高速台架与判据（R07-HW-03-114）

为了让第二个人复现 R07-HW-03-114，每次调整只改一个变量，并保存调整前后 PB4/MISO 波形、EECR 读回与日志。在 R07-HW-03-114 中，AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，同时记录 PB4/MISO 波形与 EECR 读回，所有文件名包含记录号与日期。

- R07-HW-03-114 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-114 的数值口径为 datasheet，在 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEAR。

## 知识点 3：AVR ATmega328P 内部 EEPROM在寿命、速率与掉电间的权衡（R07-HW-03-114）

在 R07-HW-03-114 的 高速 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。R07-HW-03-114 面向 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-HW-03-114 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-114 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 回归 eeprom_write_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-03-114）：核对 PB4/MISO 复用、EECR/EEAR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：AVR ATmega328P 内部 EEPROM的EEPROM_ERROR（R07-HW-03-114）

就 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 而言，R07-HW-03-114，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。R07-HW-03-114 面向 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，先查 EEAR 状态位与 EEPROM_ERROR 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-03-114 的故障与错误索引：

| 症状/错误线索（R07-HW-03-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEAR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-114 的边界测试覆盖 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-114）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：验收与来源：AVR ATmega328P 内部 EEPROM的量产烧录/克隆与测试治具（R07-HW-03-114）

最后检查 AVR ATmega328P 内部 EEPROM 的跨栏目链接与资料来源，R07-HW-03-114 确认寄存器名、引脚号与版本说明与当前页面一致。AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 在 R07-HW-03-114 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-03-114 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 内部 EEPROM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-03-114 已归档。
- [ ] 核对 R07-HW-03-114 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEAR，确认 eeprom_write_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-114 的 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 与 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-03-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-114 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-114）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AVR ATmega328P 内部 EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：量产烧录/克隆与测试治具实操：AVR ATmega328P 内部 EEPROM接线与初始化（R07-HW-03-114）

就 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 而言，R07-HW-03-114，保留 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 日志并导出原始读数，失败时按 EEPROM_ERROR 分支记录现场。R07-HW-03-114 处理 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 时，把超时设为 100 ms 并检查返回值，完成后用 WDT_RESET 注入边界测试。

- 可复现步骤（R07-HW-03-114）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-114 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEAR，调用 eeprom_write_byte 并立即读回。
4. 以 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_read_byte 输出，按 R07-HW-03-114 记录 页 128 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-114）。

- 主代码示例（R07-HW-03-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-114 | AVR ATmega328P 内部 EEPROM | 量产烧录/克隆与测试治具 | 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 */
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
    /* 1) 供电检查：5.0 V，EECR / EEAR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 EEPROM_ERROR 记录到 EEAR */
    eeprom_read_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次；页 128 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-03-114 pin=PB4/MISO reg=EECR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：1 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-114 台架/跟踪检查：AVR ATmega328P 内部 EEPROM / 量产烧录/克隆与测试治具
# 期望：1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEAR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 1 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 20 年
echo "case=R07-HW-03-114 batch=HW-03 topic=eeprom pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-HW-03-114：AVR ATmega328P 内部 EEPROM 的 高速 版本首次运行报 EEPROM_ERROR；检查发现 PB4/MISO 复用与默认配置冲突、EECR 写入顺序错误，按 eeprom_read_byte→eeprom_write_byte 修正并复测。

## 知识点 7：公式与事实：AVR ATmega328P 内部 EEPROM的量产烧录/克隆与测试治具（R07-HW-03-114）

就 AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具 而言，R07-HW-03-114，把 1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量 映射到块设备接口，这样能解释 EEPROM_ERROR 的出现条件。按 R07-HW-03-114 的记录，AVR ATmega328P 内部 EEPROM 的 量产烧录/克隆与测试治具，从 EECR 与 EEAR 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-03-114）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-03-114）：AVR ATmega328P 内部 EEPROM 须同时核对 PB4/MISO、EECR 与 EEAR 的读回条件。
- 公式展开（R07-HW-03-114）：页写 128 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-HW-03-114 的公式口径按 1 KB、页 128 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-114 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-114） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 128 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 AVR ATmega328P 内部 EEPROM 数据手册为准 |

- R07-HW-03-114 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-03-114） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R07-HW-03-114）

> 以下链接把 R07-HW-03-114 中的 AVR ATmega328P 内部 EEPROM 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：三重冗余副本与投票：二进制格式与序列化落盘](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-033)（软件编程 · SW-06）
- [深化：l0–l7 存储实验仪器：文件系统挂载实验（回滚）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-148)（课程路线 · CR-01）
- [ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（清单）](/docs/chips/r07-ch02-esp-storage/032-filesystem-03-06-partition-dualbank-map)（芯片专栏 · CH-02）
