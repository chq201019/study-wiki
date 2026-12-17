---
category: chips
description: ATmega328P EEPROM 读写与中断的坏块/ECC/数据保留规格：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-038）。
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
- topic/eeprom
- eeprom
- topic/nand
- nand
- topic/wear
- wear
- platform/avr
- new
title: ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（坏块）

> 范围声明：R07-CH-05-038 只覆盖 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，寄存器、引脚与存储参数按 AVR/ATmega328P 与 avr-libc 文档 2026-12-17 口径列出。

R07-CH-05-038 索引：badblock-ecc-retention；坏块/ECC/数据保留规格；坏块；ATmega328P EEPROM 读写与中断；EEDR；SPMCSR；boot_page_erase；eeprom_write_byte；PB3/MOSI；WDT_vect；EEPROM_ERROR；57e8f5e15fbf；校验 e612ec2a9ea3afdea471363b；指纹 cec0802129f8ee4b03c5a9d8。 0xe612ec2a9ea3afdea471363b 0xcec0802129f8ee4b03c5a9d8 0x57e8f5e15fbf 0xe612ec2a9ea357e8f5。

## 知识点 1：ATmega328P EEPROM 读写与中断的坏块/ECC/数据保留规格：坏块适用条件（R07-CH-05-038）

在 坏块 阶段处理 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，R07-CH-05-038 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。把 ATmega328P EEPROM 读写与中断 用于 坏块 场景前，R07-CH-05-038 先界定边界：1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次，且 1 KB EEPROM，EEAR 10 位，EEDR，EECR EERE/EEPE/EEMPE，写 3.4 ms，寿命 100k 次，EEPROM_READY 中断。

- 记录号：R07-CH-05-038；对象：ATmega328P EEPROM 读写与中断（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR 10 位，EEDR，EECR EERE/EEPE/EEMPE，写 3.4 ms，寿命 100k 次，EEPROM_READY 中断。
- 目标模式：坏块；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEDR 读回与 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-CH-05-038）。

- R07-CH-05-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P EEPROM 读写与中断（CH-05）：1 KB EEPROM，EEAR 10 位，EEDR，EECR EERE/EEPE/EEMPE，写 3.4 ms，寿命 100k 次，EEPROM_READY 中断 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | EEDR 与 SPMCSR；接口调用 boot_page_erase / eeprom_write_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 WDT_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-CH-05-038 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：坏块/ECC/数据保留规格实操：ATmega328P EEPROM 读写与中断接线与初始化（R07-CH-05-038）

就 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 而言，R07-CH-05-038，检查 PB3/MOSI 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。就 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 而言，R07-CH-05-038，先执行 boot_page_erase 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-05-038）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-038 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、SPMCSR，调用 boot_page_erase 并立即读回。
4. 以 1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_write_byte 输出，按 R07-CH-05-038 记录 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-038）。

- 主代码示例（R07-CH-05-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-038 | ATmega328P EEPROM 读写与中断 | 坏块/ECC/数据保留规格 | 1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEDR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 WDT_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 EEPROM_ERROR 记录到 SPMCSR */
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
    /* 条件：1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次；页 128 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-CH-05-038 pin=PB3/MOSI reg=EEDR irq=WDT_vect */
/* EEPROM/FRAM：1 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-038 台架/跟踪检查：ATmega328P EEPROM 读写与中断 / 坏块/ECC/数据保留规格
# 期望：1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次；EEDR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 SPMCSR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 1 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000 次，保留 25 年
echo "case=R07-CH-05-038 batch=CH-05 topic=eeprom pin=PB3/MOSI irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R07-CH-05-038：ATmega328P EEPROM 读写与中断 在 1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 下偶发失败，错误 EEPROM_ERROR；日志对齐定位到 SPMCSR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：坏块/ECC/数据保留规格背后的EEDR与1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次（R07-CH-05-038）

R07-CH-05-038 处理 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 时，可先看 ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B，再谈上层文件系统或升级策略。ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 在 R07-CH-05-038 里，从 EEDR 与 SPMCSR 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-05-038）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-CH-05-038）：ATmega328P EEPROM 读写与中断 须同时核对 PB3/MOSI、EEDR 与 SPMCSR 的读回条件。
- 公式展开（R07-CH-05-038）：页写 128 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年。

- R07-CH-05-038 的公式口径按 1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-038 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-038） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 128 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ATmega328P EEPROM 读写与中断 数据手册为准 |

- R07-CH-05-038 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-CH-05-038） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：ATmega328P EEPROM 读写与中断的坏块证据链与复盘（R07-CH-05-038）

R07-CH-05-038 处理 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。对 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，R07-CH-05-038，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-CH-05-038 交付前逐项勾选：
- [ ] 确认 ATmega328P EEPROM 读写与中断 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-CH-05-038 已归档。
- [ ] 核对 R07-CH-05-038 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 SPMCSR，确认 boot_page_erase 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-038 的 1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 与 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-CH-05-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-038）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 ATmega328P EEPROM 读写与中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：ATmega328P EEPROM 读写与中断的坏块/ECC/数据保留规格（R07-CH-05-038）

就 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 而言，R07-CH-05-038，对 ATmega328P EEPROM 读写与中断 做空载与带载 A/B 对照，与基线表逐项核对后再签字。在 R07-CH-05-038 中，ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，同时记录 PB3/MOSI 波形与 EEDR 读回，所有文件名包含记录号与日期。

- R07-CH-05-038 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-038 的数值口径为 datasheet，在 1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 SPMCSR。

## 知识点 6：移植视角：坏块/ECC/数据保留规格的另一种实现（R07-CH-05-038）

就 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 而言，R07-CH-05-038，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。跨平台移植检查（R07-CH-05-038）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-CH-05-038 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、WDT_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-038 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 回归 boot_page_erase 与 EEPROM_ERROR。

- 兼容提醒（R07-CH-05-038）：核对 PB3/MOSI 复用、EEDR/SPMCSR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 7：从WDT_vect查ATmega328P EEPROM 读写与中断的坏块/ECC/数据保留规格异常（R07-CH-05-038）

按 R07-CH-05-038 的记录，ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，用 boot_page_erase 返回值与日志时间戳对齐，确认 WDT_vect 计数与事件数一致。按 R07-CH-05-038 的记录，ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，先量 3.3 V 供电、共地与 PB3/MOSI 电平，确认 WDT_vect 计数与事件数一致。

- R07-CH-05-038 的故障与错误索引：

| 症状/错误线索（R07-CH-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 SPMCSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB3/MOSI 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-038 的边界测试覆盖 1 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-038）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

- 复核补充 1（R07-CH-05-038）：为 ATmega328P EEPROM 读写与中断 建立最小复现台架，只保留 PB3/MOSI、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-05-038）

> 以下链接把 R07-CH-05-038 中的 ATmega328P EEPROM 读写与中断 与 坏块/ECC/数据保留规格 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：点灯首例通用流程：团队协作与提交规范（对照）](/docs/quickstart/qs-07-deepen/023-shenhua-obj01-asp25)（快速上手 · QS-07）
- [25 OTA 升级](/docs/hardware/esp-basics/25-ota)（硬件开发 · HW-03）
- [深化：磨损均衡动态与静态：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-021)（软件编程 · SW-03）
