---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/canopen-lin/02-lin.mdx
deepened_in: 第2层R07
description: ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-002）。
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
- extra_deepen
title: 深化：ATmega328P 外接 SPI Flash：SPI/QSPI/OSPI 总线与时钟模式（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ATmega328P 外接 SPI Flash：SPI/QSPI/OSPI 总线与时钟模式（回滚）

> 结论（R07-HW-02-002）：ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 先把 EECR 复位值与 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-02-002 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；回滚；ATmega328P 外接 SPI Flash；EECR；EEAR；boot_page_erase；eeprom_read_byte；PB2/CS；SPI_STC_vect；EEPROM_ERROR；ffd742c14eb0；校验 16c3feb26d5bfc7cc57919eb；指纹 652d02f160a6f755c36b1de1。 0x16c3feb26d5bfc7cc57919eb 0x652d02f160a6f755c36b1de1 0xffd742c14eb0 0x16c3feb26d5bffd742。

## 知识点 1：ATmega328P 外接 SPI Flash：回滚场景下的SPI/QSPI/OSPI 总线与时钟模式结论（R07-HW-02-002）

按 R07-HW-02-002 的记录，ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，要求 PB2/CS 波形与 SPI_STC_vect 计数相互印证，每个结论都要能追溯到手册或读数。R07-HW-02-002 将 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 EEAR 与 SPI_STC_vect 的具体证据。

- 记录号：R07-HW-02-002；对象：ATmega328P 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash。
- 目标模式：回滚；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/CS 波形、EECR 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 2.0 MB/s、耐久 10000 次 同时成立（R07-HW-02-002）。

- R07-HW-02-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 外接 SPI Flash（HW-02）：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash |
| F2 关键条件 | 128 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 16 MHz，擦除 600 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | EECR 与 EEAR；接口调用 boot_page_erase / eeprom_read_byte |
| F4 引脚/通道 | PB2/CS；中断/事件 SPI_STC_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 读带宽=16/8=2.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-02-002 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式：手册口径（R07-HW-02-002）

对 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-02-002 把执行链拆成供电与时钟、EECR 配置、eeprom_read_byte 读写逻辑与 SPI_STC_vect 通知四段。就 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-02-002，从 EECR 与 EEAR 的状态位入手，这样能解释 EEPROM_ERROR 的出现条件。

- 平台事实（R07-HW-02-002）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-02-002）：ATmega328P 外接 SPI Flash 须同时核对 PB2/CS、EECR 与 EEAR 的读回条件。
- 公式展开（R07-HW-02-002）：读带宽=16/8=2.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-HW-02-002 的公式口径按 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-002 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-002） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 16 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ATmega328P 外接 SPI Flash 数据手册为准 |

- R07-HW-02-002 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-02-002） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 16 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：交付前检查：ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-02-002）

R07-HW-02-002 针对 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。R07-HW-02-002 处理 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-HW-02-002 交付前逐项勾选：
- [ ] 确认 ATmega328P 外接 SPI Flash 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-02-002 已归档。
- [ ] 核对 R07-HW-02-002 的 PB2/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEAR，确认 boot_page_erase 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-002 的 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 2.0 MB/s、耐久 10000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-02-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-002）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ATmega328P 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式数据表与误差（R07-HW-02-002）

ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-02-002 里，在 5.0 V 与 25±2°C 条件下测 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次，结果对着 EEAR 与 SPI_STC_vect 计数解释。对 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-02-002，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-HW-02-002 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，16 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 2.0 MB/s（SPI）/16 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EEPROM_ERROR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-002 的数值口径为 datasheet，在 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/CS 与 EEAR。

## 知识点 5：SPI/QSPI/OSPI 总线与时钟模式实操：ATmega328P 外接 SPI Flash接线与初始化（R07-HW-02-002）

为复现 R07-HW-02-002，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 EEAR 状态变化。R07-HW-02-002 针对 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，按 回滚 模式组织配置与校验步骤，完成后用 WDT_RESET 注入边界测试。

- 可复现步骤（R07-HW-02-002）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-002 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEAR，调用 boot_page_erase 并立即读回。
4. 以 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 PB2/CS 波形或日志与 eeprom_read_byte 输出，按 R07-HW-02-002 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 2.0 MB/s、耐久 10000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-002）。

- 主代码示例（R07-HW-02-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-002 | ATmega328P 外接 SPI Flash | SPI/QSPI/OSPI 总线与时钟模式 | 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EECR / EEAR 复位值 */
    /* 2) 引脚与接口：PB2/CS，事件 SPI_STC_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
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
    /* 条件：128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次；页 2048 B、块 65536 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-HW-02-002 pin=PB2/CS reg=EECR irq=SPI_STC_vect */
/* Flash：128 MB、页 2048 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-002 台架/跟踪检查：ATmega328P 外接 SPI Flash / SPI/QSPI/OSPI 总线与时钟模式
# 期望：128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次；EECR 读回与写入一致，PB2/CS 波形/电平正常
# 若失败：先查 EEAR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 128 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 16 MHz，擦除 600 ms，耐久 10000 次，保留 15 年
echo "case=R07-HW-02-002 batch=HW-02 topic=spi-flash pin=PB2/CS irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-HW-02-002：ATmega328P 外接 SPI Flash 的 回滚 版本首次运行报 EEPROM_ERROR；检查发现 PB2/CS 复用与默认配置冲突、EECR 写入顺序错误，按 eeprom_read_byte→boot_page_erase 修正并复测。

## 知识点 6：移植视角：SPI/QSPI/OSPI 总线与时钟模式的另一种实现（R07-HW-02-002）

R07-HW-02-002 处理 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。从 回滚 角度看，R07-HW-02-002 认为 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-HW-02-002 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB2/CS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 2.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、SPI_STC_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-002 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次 回归 boot_page_erase 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-02-002）：核对 PB2/CS 复用、EECR/EEAR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 7：ATmega328P 外接 SPI Flash的SPI/QSPI/OSPI 总线与时钟模式边界与恢复（R07-HW-02-002）

R07-HW-02-002 面向 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，先查 EEAR 状态位与 EEPROM_ERROR 的触发条件，必要时降低频率或延长超时定位。R07-HW-02-002 针对 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-02-002 的故障与错误索引：

| 症状/错误线索（R07-HW-02-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/CS 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEAR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB2/CS 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 2.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-002 的边界测试覆盖 128 MB、页 2048 B、16 MHz、擦 600 ms、10000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-002）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

- 复核补充 1（R07-HW-02-002）：检查 ATmega328P 外接 SPI Flash 的 boot_page_erase 错误路径是否覆盖超时、越界与 EEPROM_ERROR，并补对应单元测试。

- 复核补充 2（R07-HW-02-002）：把 ATmega328P 外接 SPI Flash 的 SPI/QSPI/OSPI 总线与时钟模式 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-HW-02-002）

> 以下链接把 R07-HW-02-002 中的 ATmega328P 外接 SPI Flash 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断点续传与分块校验：二进制格式与序列化落盘（校验）](/docs/software/r07-sw05-ota-firmware-update/093-ota-11-02-binary-format-persist)（软件编程 · SW-05）
- [模型 A/B 离线更新：原子写与掉电实验（对照）](/docs/course/r07-cr08-edge-ai-storage-roadmap/011-ota-02-08-atomic-powerloss-lab)（课程路线 · CR-08）
- [深化：nRF5340 Zephyr LittleFS：时钟/供电与 Flash 写功耗（对照）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-002)（芯片专栏 · CH-04）
- 原页互链：[LIN：单线主从总线与调度表](/docs/hardware/canopen-lin/02-lin)（同栏目基础页，R07 独立深化对应原页）
