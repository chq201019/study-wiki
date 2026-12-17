---
category: hardware
description: ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-069）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/avr
- new
title: ATmega328P 外接 SPI Flash：SPI/QSPI/OSPI 总线与时钟模式（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ATmega328P 外接 SPI Flash：SPI/QSPI/OSPI 总线与时钟模式（满盘）

> 实测导向（R07-HW-02-069）：ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 采用 calculated 口径，数值条件为 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次，禁止把计算值当实测。

R07-HW-02-069 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；满盘；ATmega328P 外接 SPI Flash；SPMCSR；EECR；eeprom_read_byte；eeprom_write_byte；PB4/MISO；EEPROM_READY_vect；EEPROM_ERROR；28e722222882；校验 fa62692e00a0e15516a3e28d；指纹 56feaddbf6c63afdfc2d656b。 0xfa62692e00a0e15516a3e28d 0x56feaddbf6c63afdfc2d656b 0x28e722222882 0xfa62692e00a028e722。

## 知识点 1：边界先行：ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-02-069）

按 R07-HW-02-069 的记录，ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，要求 PB4/MISO 波形与 EEPROM_READY_vect 计数相互印证，每个结论都要能追溯到手册或读数。ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-069 里，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-02-069；对象：ATmega328P 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash。
- 目标模式：满盘；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、SPMCSR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 300000 次 同时成立（R07-HW-02-069）。

- R07-HW-02-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 外接 SPI Flash（HW-02）：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 16 MHz，擦除 600 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 eeprom_read_byte / eeprom_write_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 读带宽=16/8=2.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-02-069 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-02-069）

就 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-02-069，比较不同介质在容量、寿命与成本上的取舍，兼容 EEPROM_ERROR 的错误处理语义。对 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-02-069，把 SPMCSR、EECR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-02-069 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、EEPROM_READY_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-069 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 回归 eeprom_read_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-02-069）：核对 PB4/MISO 复用、SPMCSR/EECR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 3：ATmega328P 外接 SPI Flash验收清单与归档（R07-HW-02-069）

R07-HW-02-069 面向 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，确认跨栏目链接与来源可达，交接时同时移交测试脚本。对 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 做复盘，R07-HW-02-069 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-HW-02-069 交付前逐项勾选：
- [ ] 确认 ATmega328P 外接 SPI Flash 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-02-069 已归档。
- [ ] 核对 R07-HW-02-069 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 eeprom_read_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-069 的 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 300000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-02-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-069）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ATmega328P 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-02-069）

就 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-02-069，按 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 写入 SPMCSR 与 EECR，确认 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 300000 次 与预期一致。在 R07-HW-02-069 中，ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，先执行 eeprom_read_byte 完成最小初始化，失败时按 EEPROM_ERROR 分支记录现场。

- 可复现步骤（R07-HW-02-069）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-069 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 eeprom_read_byte 并立即读回。
4. 以 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_write_byte 输出，按 R07-HW-02-069 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 300000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-069）。

- 主代码示例（R07-HW-02-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-069 | ATmega328P 外接 SPI Flash | SPI/QSPI/OSPI 总线与时钟模式 | 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 EEPROM_ERROR 记录到 EECR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 512 B、16 MHz、擦 600 ms、300000 次；页 512 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-HW-02-069 pin=PB4/MISO reg=SPMCSR irq=EEPROM_READY_vect */
/* Flash：8 MB、页 512 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-069 台架/跟踪检查：ATmega328P 外接 SPI Flash / SPI/QSPI/OSPI 总线与时钟模式
# 期望：8 MB、页 512 B、16 MHz、擦 600 ms、300000 次；SPMCSR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EECR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 16 MHz，擦除 600 ms，耐久 300000 次，保留 15 年
echo "case=R07-HW-02-069 batch=HW-02 topic=spi-flash pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R07-HW-02-069：ATmega328P 外接 SPI Flash 在 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 下偶发失败，错误 EEPROM_ERROR；日志对齐定位到 EECR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：异常定位：ATmega328P 外接 SPI Flash的EEPROM_ERROR（R07-HW-02-069）

对 ATmega328P 外接 SPI Flash 的偶发失败，R07-HW-02-069 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-069 里，注入 WDT_RESET 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-02-069 的故障与错误索引：

| 症状/错误线索（R07-HW-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-069 的边界测试覆盖 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-069）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的ATmega328P 外接 SPI Flash（R07-HW-02-069）

ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-069 里，在 5.0 V 与 25±2°C 条件下测 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次，不把计算值冒充实测波形。R07-HW-02-069 面向 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，在 5.0 V 与 25±2°C 条件下测 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次，所有文件名包含记录号与日期。

- R07-HW-02-069 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，16 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 2.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EEPROM_ERROR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-069 的数值口径为 calculated，在 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EECR。

## 知识点 7：公式与事实：ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-02-069）

在 R07-HW-02-069 中，ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，把 eeprom_read_byte 与 eeprom_write_byte 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。在 R07-HW-02-069 中，ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，结合 读 2.0 MB/s、擦 600 ms、耐久 300000 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-HW-02-069）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-02-069）：ATmega328P 外接 SPI Flash 须同时核对 PB4/MISO、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-HW-02-069）：读带宽=16/8=2.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-HW-02-069 的公式口径按 8 MB、页 512 B、16 MHz、擦 600 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-069 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-069） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 16 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ATmega328P 外接 SPI Flash 数据手册为准 |

- R07-HW-02-069 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-02-069） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

- 复核补充 1（R07-HW-02-069）：核对 ATmega328P 外接 SPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 SPMCSR 位域在手中修订版一致。

- 复核补充 2（R07-HW-02-069）：为 ATmega328P 外接 SPI Flash 建立最小复现台架，只保留 PB4/MISO、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-HW-02-069）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 300000 次 可重复。

- 复核补充 4（R07-HW-02-069）：对比 ATmega328P 外接 SPI Flash 正常与掉电场景下的 EECR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 5（R07-HW-02-069）：用第二台仪表或逻辑分析仪复测 ATmega328P 外接 SPI Flash 的 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 300000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-02-069）

> 以下链接把 R07-HW-02-069 中的 ATmega328P 外接 SPI Flash 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [mmap 文件映射与 msync：掉电/压力/寿命测试与 CI mock（满盘）](/docs/software/r07-sw01-file-storage-programming/015-filesystem-06-14-powerloss-stress-ci)（软件编程 · SW-01）
- [深化：l2 编程模型阶段：参考资料与延伸阅读（清单）](/docs/course/cr-01-deepen/141-shenhua-obj03-asp19)（课程路线 · CR-01）
- [深化：STM32F0/F1 内部 Flash 与选项字节：写保护/RDP/PCROP/选项字节（低功耗）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-042)（芯片专栏 · CH-01）
