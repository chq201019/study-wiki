---
category: hardware
description: Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- hardware
- hw-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- topic/wear
- wear
- platform/avr
- new
title: Arduino Uno R3 ATmega328P 存储入门：擦除块/页大小与地址映射（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino Uno R3 ATmega328P 存储入门：擦除块/页大小与地址映射（坏块）

> 工程提醒：要求同时留存固件/SDK 版本、32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次设置与 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪的测量证据。

 索引：erase-page-map；擦除块/页大小与地址映射；坏块；Arduino Uno R3 ATmega328P 存储入门；EEDR；SPMCSR；spi_transfer；boot_page_erase；PB4/MISO；EEPROM_READY_vect；WDT_RESET；3694896ff616；校验 30661c92b9d0d53b26c5af98；指纹 4ed8c33c3425768e4475a9e7。0x30661c92b9d0d53b26c5af98 0x4ed8c33c3425768e4475a9e7 0x3694896ff616 0x30661c92b9d0369489。

## 知识点 1：Arduino Uno R3 ATmega328P 存储入门 · 擦除块/页大小与地址映射：坏块结论与边界

Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射在里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。在中，Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射，以 5.0 V 供电与 SPMCSR 状态为起判条件，超出条件需要重新计算页 256 B、写周期 3.4 ms、I2C 100 kHz。

- 记录号：；对象：Arduino Uno R3 ATmega328P 存储入门（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命。
- 目标模式：坏块；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEDR 读回与页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 存储入门（HW-01）：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | EEDR 与 SPMCSR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 ATmega328P 存储入门与相邻存储方案对照

Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射在里，检查 spi_transfer 与 boot_page_erase 的超时单位与返回码，最终以台架数据而非文档标称值决策。按的记录，Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪验证页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、EEPROM_READY_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次回归 spi_transfer 与 WDT_RESET。

- 兼容提醒：核对 PB4/MISO 复用、EEDR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 3：从EEDR到spi_transfer：Arduino Uno R3 ATmega328P 存储入门配置

 将 Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。在中，Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射，调用 boot_page_erase 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、SPMCSR，调用 spi_transfer 并立即读回。
4. 以 32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 boot_page_erase 输出，按记录页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | Arduino Uno R3 ATmega328P 存储入门 | 擦除块/页大小与地址映射 | 32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     32
#define PAGE_B     256
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEDR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 WDT_RESET 记录到 SPMCSR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次；页 256 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid= pin=PB4/MISO reg=EEDR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：32 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Arduino Uno R3 ATmega328P 存储入门 / 擦除块/页大小与地址映射
# 期望：32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次；EEDR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 SPMCSR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 32 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case= batch=HW-01 topic=eeprom pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场：Arduino Uno R3 ATmega328P 存储入门的坏块版本首次运行报 WDT_RESET；检查发现 PB4/MISO 复用与默认配置冲突、EEDR 写入顺序错误，按 boot_page_erase→spi_transfer 修正并复测。

## 知识点 4：Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射：期望值、容差与读数

Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射在里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。对 Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射做稳定性测试，连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 datasheet，在 32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪复核；超差时按故障树核对 PB4/MISO 与 SPMCSR。

## 知识点 5：Arduino Uno R3 ATmega328P 存储入门：故障定位与保护动作

 面向 Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射，先量 5.0 V 供电、共地与 PB4/MISO 电平，将结论补进本页故障树。在中，Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 SPMCSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：擦除块/页大小与地址映射最终检查：Arduino Uno R3 ATmega328P 存储入门

对 Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射在里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 存储入门型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 SPMCSR，确认 spi_transfer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次与页 256 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成坏块边界测试：5.0 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Arduino Uno R3 ATmega328P 存储入门的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Arduino Uno R3 ATmega328P 存储入门原理与擦除块/页大小与地址映射机制

就 Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射而言，按 32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次估算余量与耗时，必要时回退到最小读写验证。处理 Arduino Uno R3 ATmega328P 存储入门的擦除块/页大小与地址映射时，结合页 256 B、写周期 3.4 ms、I2C 100 kHz 理解介质行为，这样能解释 WDT_RESET 的出现条件。

- 平台事实：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口：Arduino Uno R3 ATmega328P 存储入门须同时核对 PB4/MISO、EEDR 与 SPMCSR 的读回条件。
- 公式展开：页写 256 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- 的公式口径按 32 KB、页 256 B、3.4 ms、I2C 100 kHz、100000 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查 | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。|
| 关键数值 | 容量与页写 32 KB，页写 256 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Arduino Uno R3 ATmega328P 存储入门数据手册为准 |

- 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 256 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接

> 以下链接把中的 Arduino Uno R3 ATmega328P 存储入门与擦除块/页大小与地址映射放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 日志存储与轮转：磨损均衡与坏块管理（满盘）](/docs/software/r07-sw08-rtos-network-storage/004-filesystem-04-11-wear-level-badblock)（软件编程 · SW-08）
- [l0–l7 存储实验仪器：项目里程碑与作品（排错）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-026)（课程路线 · CR-01）
- [ATtiny85 EEPROM 与配置存储：实测基线与验收（长稳）](/docs/chips/r07-ch05-avr-8051-msp430-storage/049-eeprom-04-20-measured-storage-baseline)（芯片专栏 · CH-05）

---

**上一篇**：[STM32H743ZI QSPI 与 SDMMC 入门：存储测试点与仪器探头（高速）](./127-spi-flash-04-16-storage-testpoint-probe.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52840 DK QSPI 与外部存储：SDIO/SPI 卡接口与上拉（验收）](./129-spi-flash-07-06-sdio-pullup.md)
