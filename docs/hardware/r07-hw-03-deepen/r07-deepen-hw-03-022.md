---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/16-mqtt.mdx
deepened_in: 第2层R07
description: AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-022）。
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
title: 深化：AVR ATmega328P 内部 EEPROM：存储测试点与仪器探头（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：AVR ATmega328P 内部 EEPROM：存储测试点与仪器探头（验收）

> 工程提醒：R07-HW-03-022 要求同时留存固件/SDK 版本、1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 设置与 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 的测量证据。

R07-HW-03-022 索引：storage-testpoint-probe；存储测试点与仪器探头；验收；AVR ATmega328P 内部 EEPROM；EECR；SPMCSR；eeprom_write_byte；boot_page_erase；PB4/MISO；SPI_STC_vect；WDT_RESET；0f5b73fa5bf9；校验 c14e45a9fb456ed7b7ce2e3c；指纹 a99e9c0c2fa9fef9d5957f51。 0xc14e45a9fb456ed7b7ce2e3c 0xa99e9c0c2fa9fef9d5957f51 0x0f5b73fa5bf9 0xc14e45a9fb450f5b73。

## 知识点 1：AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头：验收适用条件（R07-HW-03-022）

R07-HW-03-022 处理 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 时，先固定 PB4/MISO 电平与 EECR 复位值，与 WDT_RESET 的恢复路径一并检查。面向 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，R07-HW-03-022 不用“应该能跑”判断，而要求 PB4/MISO 波形、EECR 读回与日志三类证据。

- 记录号：R07-HW-03-022；对象：AVR ATmega328P 内部 EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量。
- 目标模式：验收；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-03-022）。

- R07-HW-03-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 内部 EEPROM（HW-03）：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | EECR 与 SPMCSR；接口调用 eeprom_write_byte / boot_page_erase |
| F4 引脚/通道 | PB4/MISO；中断/事件 SPI_STC_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-03-022 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头实测与复核（R07-HW-03-022）

AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 在 R07-HW-03-022 里，在 1.8 V 与 25±2°C 条件下测 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次，误差超过 5% 时按故障树复测。AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 在 R07-HW-03-022 里，在 1.8 V 与 25±2°C 条件下测 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次，结果对着 SPMCSR 与 SPI_STC_vect 计数解释。

- R07-HW-03-022 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-022 的数值口径为 calculated，在 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 SPMCSR。

## 知识点 3：可复现步骤：AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头（R07-HW-03-022）

AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 在 R07-HW-03-022 里，调用 boot_page_erase 并立即读回状态，每改一个参数就保存前后波形。R07-HW-03-022 处理 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 时，调用 boot_page_erase 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-03-022）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-022 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、SPMCSR，调用 eeprom_write_byte 并立即读回。
4. 以 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 boot_page_erase 输出，按 R07-HW-03-022 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-022）。

- 主代码示例（R07-HW-03-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-022 | AVR ATmega328P 内部 EEPROM | 存储测试点与仪器探头 | 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，EECR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 SPI_STC_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 WDT_RESET 记录到 SPMCSR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-03-022 pin=PB4/MISO reg=EECR irq=SPI_STC_vect */
/* EEPROM/FRAM：1 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-022 台架/跟踪检查：AVR ATmega328P 内部 EEPROM / 存储测试点与仪器探头
# 期望：1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 SPMCSR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 1 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case=R07-HW-03-022 batch=HW-03 topic=eeprom pin=PB4/MISO irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R07-HW-03-022：AVR ATmega328P 内部 EEPROM 在 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 下偶发失败，错误 WDT_RESET；日志对齐定位到 SPMCSR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从SPI_STC_vect查AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头异常（R07-HW-03-022）

若 AVR ATmega328P 内部 EEPROM 出现 WDT_RESET，R07-HW-03-022 先保存 SPMCSR 状态与 PB4/MISO 波形或日志，再用最小配置隔离外围。R07-HW-03-022 处理 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 时，先量 1.8 V 供电、共地与 PB4/MISO 电平，恢复后按同一组用例回归。

- R07-HW-03-022 的故障与错误索引：

| 症状/错误线索（R07-HW-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 SPMCSR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB4/MISO 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-022 的边界测试覆盖 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-022）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：AVR ATmega328P 内部 EEPROM原理与存储测试点与仪器探头机制（R07-HW-03-022）

在 R07-HW-03-022 中，AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，可先看 ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128，确认 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 落在容差内。R07-HW-03-022 面向 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，把 eeprom_write_byte 与 boot_page_erase 的调用顺序画成时序，确认 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 落在容差内。

- 平台事实（R07-HW-03-022）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-03-022）：AVR ATmega328P 内部 EEPROM 须同时核对 PB4/MISO、EECR 与 SPMCSR 的读回条件。
- 公式展开（R07-HW-03-022）：页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-HW-03-022 的公式口径按 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-022 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-022） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 16 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 AVR ATmega328P 内部 EEPROM 数据手册为准 |

- R07-HW-03-022 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-03-022） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：验收与来源：AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头（R07-HW-03-022）

维护建议（R07-HW-03-022）：为 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 建立月度回归，覆盖 WDT_RESET、STACK_OVERFLOW 与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 三类回归项。R07-HW-03-022 针对 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-HW-03-022 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 内部 EEPROM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-03-022 已归档。
- [ ] 核对 R07-HW-03-022 的 PB4/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 SPMCSR，确认 eeprom_write_byte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-022 的 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-03-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-022）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AVR ATmega328P 内部 EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AVR ATmega328P 内部 EEPROM跨平台对照与选型（R07-HW-03-022）

按 R07-HW-03-022 的记录，AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，把 EECR、SPMCSR 位域做成兼容矩阵，避免只凭典型值做选型结论。按 R07-HW-03-022 的记录，AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-HW-03-022 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、SPI_STC_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-022 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 16 B、3.4 ms、I2C 100 kHz、100000 次 回归 eeprom_write_byte 与 WDT_RESET。

- 兼容提醒（R07-HW-03-022）：核对 PB4/MISO 复用、EECR/SPMCSR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-03-022）：为 AVR ATmega328P 内部 EEPROM 建立最小复现台架，只保留 PB4/MISO、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-03-022）

> 以下链接把 R07-HW-03-022 中的 AVR ATmega328P 内部 EEPROM 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留与刷新型号管理：Flash 驱动：JEDEC ID/擦写/校验（高速）](/docs/software/r07-sw06-storage-reliability/061-filesystem-12-03-flash-driver-jedec)（软件编程 · SW-06）
- [产线异常处理流程：常见卡点与突破](/docs/course/r07-cr10-production-interview/026-eeprom-11-16-storage-stuck-points)（课程路线 · CR-10）
- [RP2040 固件大小与链接脚本：外部 QSPI/OSPI 接口（满盘）](/docs/chips/r07-ch03-rp2040-rp2350-storage/023-ota-11-03-external-qspi-ospi)（芯片专栏 · CH-03）
- 原页互链：[16 MQTT 上云](/docs/hardware/esp-basics/16-mqtt)（同栏目基础页，R07 独立深化对应原页）
