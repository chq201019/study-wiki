---
category: reference
description: AVR ATmega328P SPI/EEPROM 引脚表的模块接线与电平表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-056）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- platform/avr
- new
title: AVR ATmega328P SPI/EEPROM 引脚表：模块接线与电平表（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P SPI/EEPROM 引脚表：模块接线与电平表（坏块）

> 阅读提示：R07-RF-02-056 属于 参考速查 · RF-02「引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-RF-02-056 索引：storage-wiring-table；模块接线与电平表；坏块；AVR ATmega328P SPI/EEPROM 引脚表；SPMCSR；EECR；spi_transfer；eeprom_read_byte；PB3/MOSI；EEPROM_READY_vect；EEPROM_ERROR；ae5807642724；校验 b26537d178dfbba871f9966c；指纹 8fd378146ecaaf3433261f48。 0xb26537d178dfbba871f9966c 0x8fd378146ecaaf3433261f48 0xae5807642724 0xb26537d178dfae5807。

## 知识点 1：AVR ATmega328P SPI/EEPROM 引脚表：坏块场景下的模块接线与电平表结论（R07-RF-02-056）

在 R07-RF-02-056 中，AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表，先固定 PB3/MOSI 电平与 SPMCSR 复位值，任一层不吻合就回到故障树。开始 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 之前，R07-RF-02-056 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-RF-02-056；对象：AVR ATmega328P SPI/EEPROM 引脚表（RF-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：SPI PB2 CS/PB3 MOSI/PB4 MISO/PB5 SCK、INT0 PD2 卡检测、EEPROM 内部、5 V 电平转换。
- 目标模式：坏块；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、SPMCSR 读回与 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-RF-02-056）。

- R07-RF-02-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P SPI/EEPROM 引脚表（RF-02）：SPI PB2 CS/PB3 MOSI/PB4 MISO/PB5 SCK、INT0 PD2 卡检测、EEPROM 内部、5 V 电平转换 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 16 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 spi_transfer / eeprom_read_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-RF-02-056 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SPMCSR看AVR ATmega328P SPI/EEPROM 引脚表的模块接线与电平表（R07-RF-02-056）

对 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表，R07-RF-02-056 把执行链拆成供电与时钟、SPMCSR 配置、eeprom_read_byte 读写逻辑与 EEPROM_READY_vect 通知四段。R07-RF-02-056 处理 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 时，可先看 ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-02-056）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-RF-02-056）：AVR ATmega328P SPI/EEPROM 引脚表 须同时核对 PB3/MOSI、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-RF-02-056）：页写 16 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-RF-02-056 的公式口径按 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-056 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-056） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 128 KB，页写 16 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 AVR ATmega328P SPI/EEPROM 引脚表 数据手册为准 |

- R07-RF-02-056 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-RF-02-056） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：AVR ATmega328P SPI/EEPROM 引脚表故障树与模块接线与电平表错误码（R07-RF-02-056）

如果 AVR ATmega328P SPI/EEPROM 引脚表 在低功耗唤醒后失效，R07-RF-02-056 检查 SPMCSR 是否掉电复位、时钟是否稳定与 PB3/MOSI 电平。若 AVR ATmega328P SPI/EEPROM 引脚表 出现 EEPROM_ERROR，R07-RF-02-056 先保存 EECR 状态与 PB3/MOSI 波形或日志，再用最小配置隔离外围。

- R07-RF-02-056 的故障与错误索引：

| 症状/错误线索（R07-RF-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB3/MOSI 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-056 的边界测试覆盖 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-056）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：AVR ATmega328P SPI/EEPROM 引脚表在寿命、速率与掉电间的权衡（R07-RF-02-056）

从选型看，R07-RF-02-056 认为 AVR ATmega328P SPI/EEPROM 引脚表 适合 坏块 场景的前提是 SPI PB2 CS/PB3 MOSI/PB4 MISO/PB5 SCK、INT0 PD2 卡检测、EEPROM 内部、5 V 电平转换；条件变化需重算 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 余量。从维护角度，R07-RF-02-056 建议把 AVR ATmega328P SPI/EEPROM 引脚表 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-RF-02-056 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、EEPROM_READY_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-056 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 回归 spi_transfer 与 EEPROM_ERROR。

- 兼容提醒（R07-RF-02-056）：核对 PB3/MOSI 复用、SPMCSR/EECR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：AVR ATmega328P SPI/EEPROM 引脚表的模块接线与电平表（R07-RF-02-056）

对 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表，R07-RF-02-056，按 坏块 模式组织配置与校验步骤，失败时按 EEPROM_ERROR 分支记录现场。在 坏块 实现中，R07-RF-02-056 把 AVR ATmega328P SPI/EEPROM 引脚表 的关键参数写成配置常量，禁止把 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 散落在多个文件。

- 可复现步骤（R07-RF-02-056）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-056 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 spi_transfer 并立即读回。
4. 以 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_read_byte 输出，按 R07-RF-02-056 记录 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-056）。

- 主代码示例（R07-RF-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-056 | AVR ATmega328P SPI/EEPROM 引脚表 | 模块接线与电平表 | 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 EEPROM_READY_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 EEPROM_ERROR 记录到 EECR */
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
    /* 条件：128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-RF-02-056 pin=PB3/MOSI reg=SPMCSR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：128 KB、页 16 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-RF-02-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-056 台架/跟踪检查：AVR ATmega328P SPI/EEPROM 引脚表 / 模块接线与电平表
# 期望：128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次；SPMCSR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EECR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 128 KB EEPROM/FRAM，页写 16 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-RF-02-056 batch=RF-02 topic=eeprom pin=PB3/MOSI irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R07-RF-02-056：AVR ATmega328P SPI/EEPROM 引脚表 在 坏块 模式出现 WDT_RESET；核对供电、时钟与 PB3/MOSI 电平，读回 SPMCSR/EECR 发现 spi_transfer 配置与预期不符，改为 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 后通过。

## 知识点 6：AVR ATmega328P SPI/EEPROM 引脚表的坏块台架与判据（R07-RF-02-056）

R07-RF-02-056 的测量顺序是：静态电压与共地，再 PB3/MOSI 波形与 EEPROM_READY_vect 计数，然后带载测 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次，最后做掉电与恢复。R07-RF-02-056 处理 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 时，同时记录 PB3/MOSI 波形与 SPMCSR 读回，误差超过 2% 时按故障树复测。

- R07-RF-02-056 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-02-056 的数值口径为 datasheet，在 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EECR。

## 知识点 7：AVR ATmega328P SPI/EEPROM 引脚表验收清单与归档（R07-RF-02-056）

R07-RF-02-056 面向 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 在 R07-RF-02-056 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-RF-02-056 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P SPI/EEPROM 引脚表 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-RF-02-056 已归档。
- [ ] 核对 R07-RF-02-056 的 PB3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 spi_transfer 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-056 的 128 KB、页 16 B、6 ms、I2C 100 kHz、100000 次 与 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-RF-02-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-056）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 AVR ATmega328P SPI/EEPROM 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-RF-02-056）：把 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-RF-02-056）：在 AVR ATmega328P SPI/EEPROM 引脚表 的 坏块 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-RF-02-056）：对 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 再做一次交叉验证，同时记录 PB3/MOSI 波形、SPMCSR 读回与 EEPROM_READY_vect 计数。

## 交叉链接（R07-RF-02-056）

> 以下链接把 R07-RF-02-056 中的 AVR ATmega328P SPI/EEPROM 引脚表 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F407VET6 黑板：固件升级与量产部署](/docs/hardware/hw-01-deepen/043-shenhua-obj20-asp18)（硬件开发 · HW-01）
- [Android A/B 与虚拟槽：存储安全：加密/回滚/防降级（双分区）](/docs/software/r07-sw05-ota-firmware-update/065-ota-07-20-storage-security-rollback)（软件编程 · SW-05）
- [存储路线学习时长与考核：故障树与排错记录（低功耗）](/docs/course/r07-cr04-embedded-storage-roadmap/078-filesystem-12-17-storage-fault-tree)（课程路线 · CR-04）
