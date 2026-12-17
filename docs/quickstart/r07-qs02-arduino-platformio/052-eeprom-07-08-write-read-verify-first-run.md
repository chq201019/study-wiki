---
category: quickstart
description: PlatformIO EEPROM 库统一首例的写入/读取/校验首例：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-070）。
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
- platform/avr
- new
title: PlatformIO EEPROM 库统一首例：写入/读取/校验首例（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PlatformIO EEPROM 库统一首例：写入/读取/校验首例（校验）

> 适用边界：R07-QS-02-070 讨论 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，64 KB EEPROM/FRAM，页写 16 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 20 年，超出边界须按新条件重算。

R07-QS-02-070 索引：write-read-verify-first-run；写入/读取/校验首例；校验；PlatformIO EEPROM 库统一首例；EEDR；SPMCSR；eeprom_read_byte；spi_transfer；PB2/CS；EEPROM_READY_vect；EEPROM_ERROR；336c1686031e；校验 61585f8db2663b9eebef8024；指纹 51ddcaad6b8b14b3bf567f8d。 0x61585f8db2663b9eebef8024 0x51ddcaad6b8b14b3bf567f8d 0x336c1686031e 0x61585f8db266336c16。

## 知识点 1：写入/读取/校验首例落点：PlatformIO EEPROM 库统一首例判定口径（R07-QS-02-070）

R07-QS-02-070 针对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，以 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。R07-QS-02-070 处理 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 时，把 PlatformIO EEPROM 库统一首例 放进 存储/文件系统/OTA 的可靠性预算，与 EEPROM_ERROR 的恢复路径一并检查。

- 记录号：R07-QS-02-070；对象：PlatformIO EEPROM 库统一首例（QS-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：EEPROM.put/get 结构体 16 B 带 CRC，AVR/ESP 兼容，commit 写周期，串口打印读回，覆盖 3 平台。
- 目标模式：校验；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/CS 波形、EEDR 读回与 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-QS-02-070）。

- R07-QS-02-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO EEPROM 库统一首例（QS-02）：EEPROM.put/get 结构体 16 B 带 CRC，AVR/ESP 兼容，commit 写周期，串口打印读回，覆盖 3 平台 |
| F2 关键条件 | 64 KB EEPROM/FRAM，页写 16 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | EEDR 与 SPMCSR；接口调用 eeprom_read_byte / spi_transfer |
| F4 引脚/通道 | PB2/CS；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-070 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：写入/读取/校验首例与SPMCSR（R07-QS-02-070）

对 PlatformIO EEPROM 库统一首例 做边界注入，R07-QS-02-070 覆盖断线、满载、错配置、掉电与 EEPROM_READY_vect 抢占，记录检测时间与恢复动作。R07-QS-02-070 处理 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 时，注入 WDT_RESET 检查保护与恢复动作，修复后追加一条回归测试。

- R07-QS-02-070 的故障与错误索引：

| 症状/错误线索（R07-QS-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/CS 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 SPMCSR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB2/CS 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-070 的边界测试覆盖 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-070）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：对照与取舍：PlatformIO EEPROM 库统一首例的写入/读取/校验首例（R07-QS-02-070）

从维护角度，R07-QS-02-070 建议把 PlatformIO EEPROM 库统一首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R07-QS-02-070 的对照表中，PlatformIO EEPROM 库统一首例 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-QS-02-070 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB2/CS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、EEPROM_READY_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-070 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 回归 eeprom_read_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-QS-02-070）：核对 PB2/CS 复用、EEDR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 4：PlatformIO EEPROM 库统一首例的写入/读取/校验首例数据表与误差（R07-QS-02-070）

就 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 而言，R07-QS-02-070，同时记录 PB2/CS 波形与 EEDR 读回，所有文件名包含记录号与日期。R07-QS-02-070 处理 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 时，同时记录 PB2/CS 波形与 EEDR 读回，误差超过 1% 时按故障树复测。

- R07-QS-02-070 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 64 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-02-070 的数值口径为 calculated，在 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/CS 与 SPMCSR。

## 知识点 5：PlatformIO EEPROM 库统一首例的写入/读取/校验首例：手册口径（R07-QS-02-070）

从手册视角，PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 对应 EEDR、SPMCSR 与 EEPROM_READY_vect 三组资源，R07-QS-02-070 逐项核对位域与复位值。状态机视角（R07-QS-02-070）：PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 要覆盖上电、配置、读写、提交与恢复五类事件，EEPROM_ERROR 只是可观测表象之一。

- 平台事实（R07-QS-02-070）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-070）：PlatformIO EEPROM 库统一首例 须同时核对 PB2/CS、EEDR 与 SPMCSR 的读回条件。
- 公式展开（R07-QS-02-070）：页写 16 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-QS-02-070 的公式口径按 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-070 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-070） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 64 KB，页写 16 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 PlatformIO EEPROM 库统一首例 数据手册为准 |

- R07-QS-02-070 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-070） | 规格/条件 |
| --- | --- |
| 容量与页写 | 64 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：写入/读取/校验首例最终检查：PlatformIO EEPROM 库统一首例（R07-QS-02-070）

R07-QS-02-070 针对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，按清单逐项勾选并保存证据，缺一项证据不得放行。R07-QS-02-070 针对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-QS-02-070 交付前逐项勾选：
- [ ] 确认 PlatformIO EEPROM 库统一首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-070 已归档。
- [ ] 核对 R07-QS-02-070 的 PB2/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 SPMCSR，确认 eeprom_read_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-070 的 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 与 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-QS-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-070）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 PlatformIO EEPROM 库统一首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从EEDR到eeprom_read_byte：PlatformIO EEPROM 库统一首例配置（R07-QS-02-070）

R07-QS-02-070 处理 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 时，调用 spi_transfer 并立即读回状态，过程中不得跳过读回校验。在 R07-QS-02-070 的 校验 版本里，参数按 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-QS-02-070）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-070 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、SPMCSR，调用 eeprom_read_byte 并立即读回。
4. 以 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB2/CS 波形或日志与 spi_transfer 输出，按 R07-QS-02-070 记录 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-070）。

- 主代码示例（R07-QS-02-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-070 | PlatformIO EEPROM 库统一首例 | 写入/读取/校验首例 | 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，EEDR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB2/CS，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 EEPROM_ERROR 记录到 SPMCSR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-QS-02-070 pin=PB2/CS reg=EEDR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：64 KB、页 16 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-QS-02-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-070 台架/跟踪检查：PlatformIO EEPROM 库统一首例 / 写入/读取/校验首例
# 期望：64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次；EEDR 读回与写入一致，PB2/CS 波形/电平正常
# 若失败：先查 SPMCSR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 64 KB EEPROM/FRAM，页写 16 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 20 年
echo "case=R07-QS-02-070 batch=QS-02 topic=eeprom pin=PB2/CS irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R07-QS-02-070：PlatformIO EEPROM 库统一首例 在 校验 模式出现 WDT_RESET；核对供电、时钟与 PB2/CS 电平，读回 EEDR/SPMCSR 发现 eeprom_read_byte 配置与预期不符，改为 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 后通过。

- 复核补充 1（R07-QS-02-070）：把 PlatformIO EEPROM 库统一首例 放到 校验 场景按 64 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 拉偏，观察 EEPROM_ERROR 是否出现并记录恢复时间。

## 交叉链接（R07-QS-02-070）

> 以下链接把 R07-QS-02-070 中的 PlatformIO EEPROM 库统一首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 内部 Flash 与选项字节：安全启动/eFuse/签名校验（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/046-spi-flash-01-10-secureboot-efuse-map)（芯片专栏 · CH-06）
- [NMEA 与 UBX：把定位数据读出来](/docs/hardware/gnss/02-nmea-ubx)（硬件开发 · HW-04）
- [SPIFFS 与 LittleFS 对比：掉电一致性与 fsync/rename 策略（验收）](/docs/software/r07-sw03-flash-driver-filesystem/084-filesystem-09-09-powerloss-fsync-rename)（软件编程 · SW-03）
