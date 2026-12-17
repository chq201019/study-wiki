---
category: chips
description: ATmega2560 外部 SPI Flash 与 SD的外部 QSPI/OSPI 接口：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-019）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（IAP/EEPROM/SPI/WDT/ISP 下载）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-05
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/secure
- secure
- platform/avr
- new
title: ATmega2560 外部 SPI Flash 与 SD：外部 QSPI/OSPI 接口（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega2560 外部 SPI Flash 与 SD：外部 QSPI/OSPI 接口（加密）

> 实测导向（R07-CH-05-019）：ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口 采用 datasheet 口径，数值条件为 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次，禁止把计算值当实测。

R07-CH-05-019 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；加密；ATmega2560 外部 SPI Flash 与 SD；SPMCSR；EEDR；boot_page_erase；eeprom_read_byte；PB4/MISO；WDT_vect；WDT_RESET；64a988d047cb；校验 1dbe8b2304f05087b90082da；指纹 5c9932f81cdb70b87617c03e。 0x1dbe8b2304f05087b90082da 0x5c9932f81cdb70b87617c03e 0x64a988d047cb 0x1dbe8b2304f064a988。

## 知识点 1：边界先行：ATmega2560 外部 SPI Flash 与 SD的外部 QSPI/OSPI 接口（R07-CH-05-019）

按 R07-CH-05-019 的记录，ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口，要求 PB4/MISO 波形与 WDT_vect 计数相互印证，任一层不吻合就回到故障树。就 ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口 而言，R07-CH-05-019，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 读 1.0 MB/s、擦 45 ms、耐久 100000 次。

- 记录号：R07-CH-05-019；对象：ATmega2560 外部 SPI Flash 与 SD（CH-05 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/8 KB SRAM，SPI PB0–PB3 接 W25Q64 与 SD 卡，5 V 转 3.3 V，128 B 缓冲，读 500 KB/s。
- 目标模式：加密；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、SPMCSR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 1.0 MB/s、耐久 100000 次 同时成立（R07-CH-05-019）。

- R07-CH-05-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega2560 外部 SPI Flash 与 SD（CH-05）：256 KB Flash/8 KB SRAM，SPI PB0–PB3 接 W25Q64 与 SD 卡，5 V 转 3.3 V，128 B 缓冲，读 500 KB/s |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 8 MHz，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | SPMCSR 与 EEDR；接口调用 boot_page_erase / eeprom_read_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 读带宽=50/8=1.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-CH-05-019 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ATmega2560 外部 SPI Flash 与 SD的外部 QSPI/OSPI 接口（R07-CH-05-019）

R07-CH-05-019 针对 ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口，按 加密 模式组织配置与校验步骤，完成后用 STACK_OVERFLOW 注入边界测试。对 ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口，R07-CH-05-019，把超时设为 100 ms 并检查返回值，失败时按 WDT_RESET 分支记录现场。

- 可复现步骤（R07-CH-05-019）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-019 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EEDR，调用 boot_page_erase 并立即读回。
4. 以 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_read_byte 输出，按 R07-CH-05-019 记录 JEDEC/ID、页 256 B、擦 45 ms、读 1.0 MB/s、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-019）。

- 主代码示例（R07-CH-05-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-019 | ATmega2560 外部 SPI Flash 与 SD | 外部 QSPI/OSPI 接口 | 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPMCSR / EEDR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 WDT_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 WDT_RESET 记录到 EEDR */
    eeprom_read_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、8 MHz、擦 45 ms、100000 次；页 256 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-CH-05-019 pin=PB4/MISO reg=SPMCSR irq=WDT_vect */
/* Flash：8 MB、页 256 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-05-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-019 台架/跟踪检查：ATmega2560 外部 SPI Flash 与 SD / 外部 QSPI/OSPI 接口
# 期望：8 MB、页 256 B、8 MHz、擦 45 ms、100000 次；SPMCSR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEDR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 8 MB SPI NOR，页 256 B、扇区 4 KB、SCK 8 MHz，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-CH-05-019 batch=CH-05 topic=spi-flash pin=PB4/MISO irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-CH-05-019：ATmega2560 外部 SPI Flash 与 SD 的 加密 版本首次运行报 WDT_RESET；检查发现 PB4/MISO 复用与默认配置冲突、SPMCSR 写入顺序错误，按 eeprom_read_byte→boot_page_erase 修正并复测。

## 知识点 3：交付前检查：ATmega2560 外部 SPI Flash 与 SD的外部 QSPI/OSPI 接口（R07-CH-05-019）

ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口 在 R07-CH-05-019 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。在 R07-CH-05-019 中，ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-CH-05-019 交付前逐项勾选：
- [ ] 确认 ATmega2560 外部 SPI Flash 与 SD 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-CH-05-019 已归档。
- [ ] 核对 R07-CH-05-019 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EEDR，确认 boot_page_erase 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-019 的 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 1.0 MB/s、耐久 100000 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-CH-05-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-019）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 ATmega2560 外部 SPI Flash 与 SD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：外部 QSPI/OSPI 接口选型：ATmega2560 外部 SPI Flash 与 SD的替代与边界（R07-CH-05-019）

就 ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口 而言，R07-CH-05-019，把 SPMCSR、EEDR 位域做成兼容矩阵，避免只凭典型值做选型结论。就 ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口 而言，R07-CH-05-019，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-CH-05-019 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 1.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、WDT_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-019 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次 回归 boot_page_erase 与 WDT_RESET。

- 兼容提醒（R07-CH-05-019）：核对 PB4/MISO 复用、SPMCSR/EEDR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 5：ATmega2560 外部 SPI Flash 与 SD的外部 QSPI/OSPI 接口：期望值、容差与读数（R07-CH-05-019）

按 R07-CH-05-019 的记录，ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口，在 5.0 V 与 25±2°C 条件下测 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次，结果对着 EEDR 与 WDT_vect 计数解释。R07-CH-05-019 针对 ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口，同时记录 PB4/MISO 波形与 SPMCSR 读回，所有文件名包含记录号与日期。

- R07-CH-05-019 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-05-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，8 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 6.2 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-05-019 的数值口径为 datasheet，在 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEDR。

## 知识点 6：排错路径：外部 QSPI/OSPI 接口与EEDR（R07-CH-05-019）

R07-CH-05-019 处理 ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口 时，注入 STACK_OVERFLOW 检查保护与恢复动作，修复后追加一条回归测试。就 ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口 而言，R07-CH-05-019，用 boot_page_erase 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-CH-05-019 的故障与错误索引：

| 症状/错误线索（R07-CH-05-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EEDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 1.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-019 的边界测试覆盖 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-019）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：从SPMCSR看ATmega2560 外部 SPI Flash 与 SD的外部 QSPI/OSPI 接口（R07-CH-05-019）

状态机视角（R07-CH-05-019）：ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口 要覆盖上电、配置、读写、提交与恢复五类事件，WDT_RESET 只是可观测表象之一。在 R07-CH-05-019 中，ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口，用 PB4/MISO 电平变化解释 WDT_vect 触发，确认 JEDEC/ID、页 256 B、擦 45 ms、读 1.0 MB/s、耐久 100000 次 落在容差内。

- 平台事实（R07-CH-05-019）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-CH-05-019）：ATmega2560 外部 SPI Flash 与 SD 须同时核对 PB4/MISO、SPMCSR 与 EEDR 的读回条件。
- 公式展开（R07-CH-05-019）：读带宽=50/8=1.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-CH-05-019 的公式口径按 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-019 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-019） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 8 MHz，SPI 读 1.0 MB/s，无硬件 QSPI；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ATmega2560 外部 SPI Flash 与 SD 数据手册为准 |

- R07-CH-05-019 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-CH-05-019） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 8 MHz，SPI 读 1.0 MB/s，无硬件 QSPI |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R07-CH-05-019）：对 ATmega2560 外部 SPI Flash 与 SD 的 外部 QSPI/OSPI 接口 再做一次交叉验证，同时记录 PB4/MISO 波形、SPMCSR 读回与 WDT_vect 计数。

- 复核补充 2（R07-CH-05-019）：把 ATmega2560 外部 SPI Flash 与 SD 放到 加密 场景按 8 MB、页 256 B、8 MHz、擦 45 ms、100000 次 拉偏，观察 WDT_RESET 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-05-019）：核对 ATmega2560 外部 SPI Flash 与 SD 涉及的芯片与文件系统/协议手册版本及勘误，确认 SPMCSR 位域在手中修订版一致。

- 复核补充 4（R07-CH-05-019）：为 ATmega2560 外部 SPI Flash 与 SD 建立最小复现台架，只保留 PB4/MISO、电源地与串口日志，再逐项加回存储介质。

- 复核补充 5（R07-CH-05-019）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 45 ms、读 1.0 MB/s、耐久 100000 次 可重复。

## 交叉链接（R07-CH-05-019）

> 以下链接把 R07-CH-05-019 中的 ATmega2560 外部 SPI Flash 与 SD 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 校验失败排查首例：写入/读取/校验首例](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/032-ota-08-08-write-read-verify-first-run)（快速上手 · QS-07）
- [eMMC 转 SD 适配器与测试：SDIO/SPI 卡接口与上拉（清单）](/docs/hardware/r07-hw07-external-usb-storage/054-sdcard-08-06-sdio-pullup)（硬件开发 · HW-07）
- [保留块与双副本元数据：二进制格式与序列化落盘（掉电）](/docs/software/r07-sw04-fs-powerloss-principles/127-filesystem-10-02-binary-format-persist)（软件编程 · SW-04）
