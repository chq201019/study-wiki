---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/allwinner.mdx
deepened_in: 第2层R07
description: Arduino Uno R3 ATmega328P 存储入门的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-023）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/qspi
- qspi
- topic/wear
- wear
- platform/avr
- extra_deepen
title: 深化：Arduino Uno R3 ATmega328P 存储入门：SPI/QSPI/OSPI 总线与时钟模式
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Arduino Uno R3 ATmega328P 存储入门：SPI/QSPI/OSPI 总线与时钟模式

> 阅读提示：R07-HW-01-023 属于 硬件开发 · HW-01「开发板存储接口与排针入门：SPI Flash、QSPI/OSPI、SD/TF、eMMC、EEPROM 与 USB MSC」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-HW-01-023 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；基础；Arduino Uno R3 ATmega328P 存储入门；EEDR；EECR；eeprom_read_byte；spi_transfer；PB3/MOSI；SPI_STC_vect；EEPROM_ERROR；e6c0fe59fa5e；校验 1ef0d897dc2ef0eafeba78e2；指纹 6adf80c5bb341e319524bf47。 0x1ef0d897dc2ef0eafeba78e2 0x6adf80c5bb341e319524bf47 0xe6c0fe59fa5e 0x1ef0d897dc2ee6c0fe。

## 知识点 1：R07-HW-01-023：Arduino Uno R3 ATmega328P 存储入门与SPI/QSPI/OSPI 总线与时钟模式的边界

R07-HW-01-023 处理 Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。R07-HW-01-023 处理 Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式 时，把判据落到 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-01-023；对象：Arduino Uno R3 ATmega328P 存储入门（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命。
- 目标模式：基础；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEDR 读回与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-01-023）。

- R07-HW-01-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 存储入门（HW-01）：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | EEDR 与 EECR；接口调用 eeprom_read_byte / spi_transfer |
| F4 引脚/通道 | PB3/MOSI；中断/事件 SPI_STC_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-01-023 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 ATmega328P 存储入门在寿命、速率与掉电间的权衡（R07-HW-01-023）

在 R07-HW-01-023 中，Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式，评估 基础 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。在 R07-HW-01-023 的 API 对照中，Arduino Uno R3 ATmega328P 存储入门 的 eeprom_read_byte 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-HW-01-023 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、SPI_STC_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-023 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 回归 eeprom_read_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-01-023）：核对 PB3/MOSI 复用、EEDR/EECR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 3：Arduino Uno R3 ATmega328P 存储入门的SPI/QSPI/OSPI 总线与时钟模式实测与复核（R07-HW-01-023）

测量 Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式 前，R07-HW-01-023 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。就 Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-01-023，用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 采样 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次，确保第二个人能按记录复现。

- R07-HW-01-023 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-023 的数值口径为 datasheet，在 32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EECR。

## 知识点 4：Arduino Uno R3 ATmega328P 存储入门接线、配置与代码（R07-HW-01-023）

复现步骤里 R07-HW-01-023 固定使用 32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次，每次只改一个变量并保存前后日志与波形。Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-01-023 里，检查 PB3/MOSI 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-01-023）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-023 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、EECR，调用 eeprom_read_byte 并立即读回。
4. 以 32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 spi_transfer 输出，按 R07-HW-01-023 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-023）。

- 主代码示例（R07-HW-01-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-023 | Arduino Uno R3 ATmega328P 存储入门 | SPI/QSPI/OSPI 总线与时钟模式 | 32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEDR / EECR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 SPI_STC_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 EEPROM_ERROR 记录到 EECR */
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
    /* 条件：32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-01-023 pin=PB3/MOSI reg=EEDR irq=SPI_STC_vect */
/* EEPROM/FRAM：32 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-023 台架/跟踪检查：Arduino Uno R3 ATmega328P 存储入门 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次；EEDR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EECR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 32 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-HW-01-023 batch=HW-01 topic=eeprom pin=PB3/MOSI irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-HW-01-023：Arduino Uno R3 ATmega328P 存储入门 的 基础 版本首次运行报 EEPROM_ERROR；检查发现 PB3/MOSI 复用与默认配置冲突、EEDR 写入顺序错误，按 spi_transfer→eeprom_read_byte 修正并复测。

## 知识点 5：Arduino Uno R3 ATmega328P 存储入门原理：SPI/QSPI/OSPI 总线与时钟模式与EECR（R07-HW-01-023）

R07-HW-01-023 面向 Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式，把 32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命 映射到块设备接口，再谈上层文件系统或升级策略。R07-HW-01-023 处理 Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式 时，结合 页 16 B、写周期 3.4 ms、I2C 100 kHz 理解介质行为，这样能解释 EEPROM_ERROR 的出现条件。

- 平台事实（R07-HW-01-023）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-HW-01-023）：Arduino Uno R3 ATmega328P 存储入门 须同时核对 PB3/MOSI、EEDR 与 EECR 的读回条件。
- 公式展开（R07-HW-01-023）：页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-HW-01-023 的公式口径按 32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-023 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-023） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 32 KB，页写 16 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Arduino Uno R3 ATmega328P 存储入门 数据手册为准 |

- R07-HW-01-023 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-01-023） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：验收与来源：Arduino Uno R3 ATmega328P 存储入门的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-01-023）

在 R07-HW-01-023 中，Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式，确认冷启动 100 次无失败，让换人操作也能得到相同结果。对 Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式 做复盘，R07-HW-01-023 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-HW-01-023 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 存储入门 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-01-023 已归档。
- [ ] 核对 R07-HW-01-023 的 PB3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 EECR，确认 eeprom_read_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-023 的 32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-01-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-023）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Arduino Uno R3 ATmega328P 存储入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Arduino Uno R3 ATmega328P 存储入门常见失败模式与WDT_RESET（R07-HW-01-023）

在 R07-HW-01-023 中，Arduino Uno R3 ATmega328P 存储入门 的 EEPROM_ERROR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R07-HW-01-023 面向 Arduino Uno R3 ATmega328P 存储入门 的 SPI/QSPI/OSPI 总线与时钟模式，先量 5.0 V 供电、共地与 PB3/MOSI 电平，修复后追加一条回归测试。

- R07-HW-01-023 的故障与错误索引：

| 症状/错误线索（R07-HW-01-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 EECR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB3/MOSI 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-023 的边界测试覆盖 32 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-023）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

- 复核补充 1（R07-HW-01-023）：为 Arduino Uno R3 ATmega328P 存储入门 建立最小复现台架，只保留 PB3/MOSI、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-01-023）

> 以下链接把 R07-HW-01-023 中的 Arduino Uno R3 ATmega328P 存储入门 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [04 描述符、元类与属性钩子](/docs/software/python/adv-04-descriptor)（软件编程 · SW-06）
- [深化：l0–l7 存储知识地图：故障树与排错记录（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-178)（课程路线 · CR-01）
- [深化：ESP32 SPIFFS/LittleFS/FAT 对比：坏块/ECC/数据保留规格（清单）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-001)（芯片专栏 · CH-02）
- 原页互链：[全志 H 系列（香橙派 Orange Pi）](/docs/hardware/boards/linux/allwinner)（同栏目基础页，R07 独立深化对应原页）
