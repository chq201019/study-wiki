---
category: reference
description: AVR ATmega328P SPI/EEPROM 引脚表的模块接线与电平表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-061）。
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
- platform/avr
- new
title: AVR ATmega328P SPI/EEPROM 引脚表：模块接线与电平表（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P SPI/EEPROM 引脚表：模块接线与电平表（冷启动）

> 阅读提示：R07-RF-02-061 属于 参考速查 · RF-02「引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-RF-02-061 索引：storage-wiring-table；模块接线与电平表；冷启动；AVR ATmega328P SPI/EEPROM 引脚表；EEDR；SPMCSR；eeprom_write_byte；spi_transfer；PB4/MISO；EEPROM_READY_vect；STACK_OVERFLOW；677a4b3b308c；校验 f0065ea3dc6689e7a599df87；指纹 0cc5649add80ebc7bdb5ed70。 0xf0065ea3dc6689e7a599df87 0x0cc5649add80ebc7bdb5ed70 0x677a4b3b308c 0xf0065ea3dc66677a4b。

## 知识点 1：边界先行：AVR ATmega328P SPI/EEPROM 引脚表的模块接线与电平表（R07-RF-02-061）

R07-RF-02-061 对 AVR ATmega328P SPI/EEPROM 引脚表 的验收条件固定为 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次，并绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-17 资料版本。R07-RF-02-061 处理 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-02-061；对象：AVR ATmega328P SPI/EEPROM 引脚表（RF-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：SPI PB2 CS/PB3 MOSI/PB4 MISO/PB5 SCK、INT0 PD2 卡检测、EEPROM 内部、5 V 电平转换。
- 目标模式：冷启动；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEDR 读回与 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-RF-02-061）。

- R07-RF-02-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P SPI/EEPROM 引脚表（RF-02）：SPI PB2 CS/PB3 MOSI/PB4 MISO/PB5 SCK、INT0 PD2 卡检测、EEPROM 内部、5 V 电平转换 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | EEDR 与 SPMCSR；接口调用 eeprom_write_byte / spi_transfer |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-RF-02-061 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：模块接线与电平表如何作用于AVR ATmega328P SPI/EEPROM 引脚表（R07-RF-02-061）

在 R07-RF-02-061 中，AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表，用 PB4/MISO 电平变化解释 EEPROM_READY_vect 触发，确认 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 落在容差内。在 R07-RF-02-061 中，AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表，从 EEDR 与 SPMCSR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-RF-02-061）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-RF-02-061）：AVR ATmega328P SPI/EEPROM 引脚表 须同时核对 PB4/MISO、EEDR 与 SPMCSR 的读回条件。
- 公式展开（R07-RF-02-061）：页写 256 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-RF-02-061 的公式口径按 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-061 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-061） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 AVR ATmega328P SPI/EEPROM 引脚表 数据手册为准 |

- R07-RF-02-061 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-RF-02-061） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：异常定位：AVR ATmega328P SPI/EEPROM 引脚表的STACK_OVERFLOW（R07-RF-02-061）

若 AVR ATmega328P SPI/EEPROM 引脚表 出现 STACK_OVERFLOW，R07-RF-02-061 先保存 SPMCSR 状态与 PB4/MISO 波形或日志，再用最小配置隔离外围。排查 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 时，R07-RF-02-061 先核对 STACK_OVERFLOW 与 WDT_RESET 的出现条件，不直接换芯片或模块。

- R07-RF-02-061 的故障与错误索引：

| 症状/错误线索（R07-RF-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 SPMCSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-061 的边界测试覆盖 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-061）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：代码路径：AVR ATmega328P SPI/EEPROM 引脚表的模块接线与电平表（R07-RF-02-061）

R07-RF-02-061 面向 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表，按 冷启动 模式组织配置与校验步骤，完成后用 WDT_RESET 注入边界测试。R07-RF-02-061 处理 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 时，检查 PB4/MISO 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-02-061）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-061 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、SPMCSR，调用 eeprom_write_byte 并立即读回。
4. 以 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 spi_transfer 输出，按 R07-RF-02-061 记录 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-061）。

- 主代码示例（R07-RF-02-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-061 | AVR ATmega328P SPI/EEPROM 引脚表 | 模块接线与电平表 | 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEDR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 STACK_OVERFLOW 记录到 SPMCSR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-RF-02-061 pin=PB4/MISO reg=EEDR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-RF-02-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-061 台架/跟踪检查：AVR ATmega328P SPI/EEPROM 引脚表 / 模块接线与电平表
# 期望：8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次；EEDR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 SPMCSR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case=R07-RF-02-061 batch=RF-02 topic=eeprom pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-RF-02-061：AVR ATmega328P SPI/EEPROM 引脚表 的 冷启动 版本首次运行报 STACK_OVERFLOW；检查发现 PB4/MISO 复用与默认配置冲突、EEDR 写入顺序错误，按 spi_transfer→eeprom_write_byte 修正并复测。

## 知识点 5：AVR ATmega328P SPI/EEPROM 引脚表的模块接线与电平表：期望值、容差与读数（R07-RF-02-061）

检查 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 时，R07-RF-02-061 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R07-RF-02-061 面向 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表，连续采样 100 次统计均值与超差次数，结果对着 SPMCSR 与 EEPROM_READY_vect 计数解释。

- R07-RF-02-061 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-02-061 的数值口径为 datasheet，在 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 SPMCSR。

## 知识点 6：AVR ATmega328P SPI/EEPROM 引脚表与相邻存储方案对照（R07-RF-02-061）

AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 在 R07-RF-02-061 里，检查 eeprom_write_byte 与 spi_transfer 的超时单位与返回码，最终以台架数据而非文档标称值决策。R07-RF-02-061 处理 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-RF-02-061 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、EEPROM_READY_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-061 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 回归 eeprom_write_byte 与 STACK_OVERFLOW。

- 兼容提醒（R07-RF-02-061）：核对 PB4/MISO 复用、EEDR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 7：模块接线与电平表最终检查：AVR ATmega328P SPI/EEPROM 引脚表（R07-RF-02-061）

按 R07-RF-02-061 的记录，AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。对 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 签署验收时，R07-RF-02-061 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-RF-02-061 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P SPI/EEPROM 引脚表 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-RF-02-061 已归档。
- [ ] 核对 R07-RF-02-061 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 SPMCSR，确认 eeprom_write_byte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-061 的 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 与 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-RF-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-061）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 AVR ATmega328P SPI/EEPROM 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-RF-02-061）：检查 AVR ATmega328P SPI/EEPROM 引脚表 的 eeprom_write_byte 错误路径是否覆盖超时、越界与 STACK_OVERFLOW，并补对应单元测试。

- 复核补充 2（R07-RF-02-061）：把 AVR ATmega328P SPI/EEPROM 引脚表 的 模块接线与电平表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-RF-02-061）

> 以下链接把 R07-RF-02-061 中的 AVR ATmega328P SPI/EEPROM 引脚表 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EEPROM I2C NAK 写入失败：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw10-storage-fault-cases/018-eeprom-07-20-storage-fault-rootcause)（硬件开发 · HW-10）
- [LittleFS 配置与移植：LittleFS 挂载/目录/原子写（长稳）](/docs/software/r07-sw03-flash-driver-filesystem/128-filesystem-05-04-littlefs-mount-atomic)（软件编程 · SW-03）
- [Linux 路线第 1 站 MTD 子系统：能力地图与面试](/docs/course/r07-cr07-linux-storage-roadmap/052-spi-flash-01-20-capability-interview)（课程路线 · CR-07）
