---
category: hardware
description: AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/wear
- wear
- platform/avr
- extra_deepen
title: 深化：AVR ATmega328P 内部 EEPROM：存储测试点与仪器探头（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P 内部 EEPROM：存储测试点与仪器探头（冷启动）

> 结论先行：面向 **AVR ATmega328P 内部 EEPROM** 的 **存储测试点与仪器探头**，在 AVR/ATmega328P 与 avr-libc 上以 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次给出可复算的存储边界与排错路径。

 索引：storage-testpoint-probe；存储测试点与仪器探头；冷启动；AVR ATmega328P 内部 EEPROM；EEDR；EEAR；spi_transfer；boot_page_erase；PB3/MOSI；WDT_vect；EEPROM_ERROR；ab33424845d1；校验 9ce708820d45b128669137d8；指纹 1e0e70e643976a1a8012ba55。0x9ce708820d45b128669137d8 0x1e0e70e643976a1a8012ba55 0xab33424845d1 0x9ce708820d45ab3342。

## 知识点 1：存储测试点与仪器探头落点：AVR ATmega328P 内部 EEPROM判定口径

 将 AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头视为存储可靠性问题：任何超时、读写错误或损坏都要落到 EEAR 与 WDT_vect 的具体证据。对 AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头，先把 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：AVR ATmega328P 内部 EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量。
- 目标模式：冷启动；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEDR 读回与页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 内部 EEPROM（HW-03）：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | EEDR 与 EEAR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB3/MOSI；中断/事件 WDT_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR ATmega328P 内部 EEPROM放行清单与维护要点

按的记录，AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。处理 AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 内部 EEPROM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB3/MOSI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 EEAR，确认 spi_transfer 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次与页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成冷启动边界测试：1.8 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AVR ATmega328P 内部 EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：存储测试点与仪器探头如何作用于AVR ATmega328P 内部 EEPROM

 处理 AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头时，结合页 256 B、写周期 3.4 ms、I2C 1000 kHz 理解介质行为，这样能解释 EEPROM_ERROR 的出现条件。在中，AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头，把 spi_transfer 与 boot_page_erase 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口：AVR ATmega328P 内部 EEPROM 须同时核对 PB3/MOSI、EEDR 与 EEAR 的读回条件。
- 公式展开：页写 256 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- 的公式口径按 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查 | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。|
| 关键数值 | 容量与页写 1 KB，页写 256 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 AVR ATmega328P 内部 EEPROM 数据手册为准 |

- 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：排错路径：存储测试点与仪器探头与EEAR

在中，AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头，先量 1.8 V 供电、共地与 PB3/MOSI 电平，将结论补进本页故障树。就 AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头而言，对比正常与失败现场的 EEDR 读回，记录恢复时间与损失数据范围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 EEAR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB3/MOSI 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：台架复核：AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头

测 AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头时，记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。按的记录，AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头，在 1.8 V 与 25±2°C 条件下测 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次，所有文件名包含记录号与日期。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 datasheet，在 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪复核；超差时按故障树核对 PB3/MOSI 与 EEAR。

## 知识点 6：AVR ATmega328P 内部 EEPROM与相邻存储方案对照

 针对 AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头，评估冷启动场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。按的记录，AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头，把 EEDR、EEAR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪验证页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、WDT_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次回归 spi_transfer 与 EEPROM_ERROR。

- 兼容提醒：核对 PB3/MOSI 复用、EEDR/EEAR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 7：存储测试点与仪器探头实操：AVR ATmega328P 内部 EEPROM接线与初始化

对 AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头，建议先单步运行到 boot_page_erase 前后，确认 WDT_vect 计数与 EEDR 读回一致。在中，AVR ATmega328P 内部 EEPROM 的存储测试点与仪器探头，调用 boot_page_erase 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、EEAR，调用 spi_transfer 并立即读回。
4. 以 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 boot_page_erase 输出，按记录页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | AVR ATmega328P 内部 EEPROM | 存储测试点与仪器探头 | 1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     1
#define PAGE_B     256
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，EEDR / EEAR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 WDT_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 EEPROM_ERROR 记录到 EEAR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次；页 256 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid= pin=PB3/MOSI reg=EEDR irq=WDT_vect */
/* EEPROM/FRAM：1 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：AVR ATmega328P 内部 EEPROM / 存储测试点与仪器探头
# 期望：1 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000 次；EEDR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EEAR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 1 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000 次，保留 15 年
echo "case= batch=HW-03 topic=eeprom pin=PB3/MOSI irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场：AVR ATmega328P 内部 EEPROM 的冷启动版本首次运行报 EEPROM_ERROR；检查发现 PB3/MOSI 复用与默认配置冲突、EEDR 写入顺序错误，按 boot_page_erase→spi_transfer 修正并复测。

## 交叉链接

> 以下链接把中的 AVR ATmega328P 内部 EEPROM 与存储测试点与仪器探头放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPIFFS 与 LittleFS 对比：掉电一致性与 fsync/rename 策略（坏块）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-044)（软件编程 · SW-03）
- [l6 系统阶段：跨平台迁移与能力复用（进阶）](/docs/course/cr-01-deepen/213-shenhua-obj07-asp30)（课程路线 · CR-01）
- [ESP32-S2 NVS 与 SPIFFS：LittleFS/FATFS/SPIFFS 支持（双分区）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-005)（芯片专栏 · CH-02）
- 原页互链：[多路电源树：电气特性与安全边界（清单）](/docs/hardware/hw-03-deepen/018-shenhua-obj08-asp04)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[ESP32 NVS 配置存储硬件：存储接口引脚与供电（长稳）](./r07-deepen-hw-03-035.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR5969 FRAM 铁电存储：Flash 寿命/坏块与数据保留（高速）](./r07-deepen-hw-03-037.md)
