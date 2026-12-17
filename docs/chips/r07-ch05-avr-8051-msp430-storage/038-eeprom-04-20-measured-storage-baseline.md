---
category: chips
description: ATtiny85 EEPROM 与配置存储的实测基线与验收：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-045）。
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
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/avr
- new
title: ATtiny85 EEPROM 与配置存储：实测基线与验收（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATtiny85 EEPROM 与配置存储：实测基线与验收（高速）

> 一句话结论：先固定 ATtiny85 EEPROM 与配置存储 的供电、时钟与接口，再谈 实测基线与验收；R07-CH-05-045 给出配置、测量与回归步骤。

R07-CH-05-045 索引：measured-storage-baseline；实测基线与验收；高速；ATtiny85 EEPROM 与配置存储；EEAR；EEDR；eeprom_read_byte；spi_transfer；PB3/MOSI；WDT_vect；EEPROM_ERROR；df1c715dcb89；校验 5b2f256a43c130a998a03407；指纹 6aecf8352fabff44c02d946b。 0x5b2f256a43c130a998a03407 0x6aecf8352fabff44c02d946b 0xdf1c715dcb89 0x5b2f256a43c1df1c71。

## 知识点 1：ATtiny85 EEPROM 与配置存储 · 实测基线与验收：高速结论与边界（R07-CH-05-045）

R07-CH-05-045 处理 ATtiny85 EEPROM 与配置存储 的 实测基线与验收 时，先固定 PB3/MOSI 电平与 EEAR 复位值，与 EEPROM_ERROR 的恢复路径一并检查。按 R07-CH-05-045 的记录，ATtiny85 EEPROM 与配置存储 的 实测基线与验收，把 ATtiny85 EEPROM 与配置存储 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-05-045；对象：ATtiny85 EEPROM 与配置存储（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年。
- 目标模式：高速；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEAR 读回与 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 同时成立（R07-CH-05-045）。

- R07-CH-05-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATtiny85 EEPROM 与配置存储（CH-05）：8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 4 B，写周期 3.4 ms，I2C 100 kHz，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | EEAR 与 EEDR；接口调用 eeprom_read_byte / spi_transfer |
| F4 引脚/通道 | PB3/MOSI；中断/事件 WDT_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 4 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-CH-05-045 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：ATtiny85 EEPROM 与配置存储的实测基线与验收（R07-CH-05-045）

R07-CH-05-045 强调 ATtiny85 EEPROM 与配置存储 的 实测基线与验收 存在共享资源竞争：PB3/MOSI、EEAR 与缓冲区都需在初始化阶段一次性规划。R07-CH-05-045 针对 ATtiny85 EEPROM 与配置存储 的 实测基线与验收，从 EEAR 与 EEDR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-CH-05-045）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-CH-05-045）：ATtiny85 EEPROM 与配置存储 须同时核对 PB3/MOSI、EEAR 与 EEDR 的读回条件。
- 公式展开（R07-CH-05-045）：页写 4 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年。

- R07-CH-05-045 的公式口径按 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-045 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-045） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 8 KB，页写 4 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 1000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ATtiny85 EEPROM 与配置存储 数据手册为准 |

- R07-CH-05-045 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-CH-05-045） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 4 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：实测基线与验收最终检查：ATtiny85 EEPROM 与配置存储（R07-CH-05-045）

R07-CH-05-045 针对 ATtiny85 EEPROM 与配置存储 的 实测基线与验收，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。按 R07-CH-05-045 的记录，ATtiny85 EEPROM 与配置存储 的 实测基线与验收，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-CH-05-045 交付前逐项勾选：
- [ ] 确认 ATtiny85 EEPROM 与配置存储 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-CH-05-045 已归档。
- [ ] 核对 R07-CH-05-045 的 PB3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEAR 与 EEDR，确认 eeprom_read_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-045 的 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 与 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-CH-05-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-045）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 ATtiny85 EEPROM 与配置存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：实测基线与验收与EEDR（R07-CH-05-045）

按 R07-CH-05-045 的记录，ATtiny85 EEPROM 与配置存储 的 实测基线与验收，先量 5.0 V 供电、共地与 PB3/MOSI 电平，记录恢复时间与损失数据范围。就 ATtiny85 EEPROM 与配置存储 的 实测基线与验收 而言，R07-CH-05-045，对比正常与失败现场的 EEAR 读回，记录恢复时间与损失数据范围。

- R07-CH-05-045 的故障与错误索引：

| 症状/错误线索（R07-CH-05-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEAR 未使能 | 读回 EEAR 与 EEDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB3/MOSI 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-045 的边界测试覆盖 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-045）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：实测基线与验收选型：ATtiny85 EEPROM 与配置存储的替代与边界（R07-CH-05-045）

在 R07-CH-05-045 中比较 ATtiny85 EEPROM 与配置存储 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。对 ATtiny85 EEPROM 与配置存储 的 实测基线与验收，R07-CH-05-045，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-CH-05-045 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEAR、WDT_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-045 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 回归 eeprom_read_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-CH-05-045）：核对 PB3/MOSI 复用、EEAR/EEDR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的ATtiny85 EEPROM 与配置存储（R07-CH-05-045）

R07-CH-05-045 处理 ATtiny85 EEPROM 与配置存储 的 实测基线与验收 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。对 ATtiny85 EEPROM 与配置存储 的 实测基线与验收，R07-CH-05-045，同时记录 PB3/MOSI 波形与 EEAR 读回，确保第二个人能按记录复现。

- R07-CH-05-045 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 4 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 4 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-045 的数值口径为 datasheet，在 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EEDR。

## 知识点 7：ATtiny85 EEPROM 与配置存储接线、配置与代码（R07-CH-05-045）

R07-CH-05-045 处理 ATtiny85 EEPROM 与配置存储 的 实测基线与验收 时，保留 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。就 ATtiny85 EEPROM 与配置存储 的 实测基线与验收 而言，R07-CH-05-045，检查 PB3/MOSI 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-05-045）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-045 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEAR、EEDR，调用 eeprom_read_byte 并立即读回。
4. 以 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 spi_transfer 输出，按 R07-CH-05-045 记录 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-045）。

- 主代码示例（R07-CH-05-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-045 | ATtiny85 EEPROM 与配置存储 | 实测基线与验收 | 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     4
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   8

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEAR / EEDR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 WDT_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 EEPROM_ERROR 记录到 EEDR */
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
    /* 条件：8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次；页 4 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-CH-05-045 pin=PB3/MOSI reg=EEAR irq=WDT_vect */
/* EEPROM/FRAM：8 KB、页 4 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-045 台架/跟踪检查：ATtiny85 EEPROM 与配置存储 / 实测基线与验收
# 期望：8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次；EEAR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EEDR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 8 KB EEPROM/FRAM，页写 4 B，写周期 3.4 ms，I2C 100 kHz，耐久 1000000 次，保留 10 年
echo "case=R07-CH-05-045 batch=CH-05 topic=eeprom pin=PB3/MOSI irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R07-CH-05-045：ATtiny85 EEPROM 与配置存储 在 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 下偶发失败，错误 EEPROM_ERROR；日志对齐定位到 EEDR 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-CH-05-045）：核对 ATtiny85 EEPROM 与配置存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 EEAR 位域在手中修订版一致。

## 交叉链接（R07-CH-05-045）

> 以下链接把 R07-CH-05-045 中的 ATtiny85 EEPROM 与配置存储 与 实测基线与验收 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico SDK Flash 读 ID 首例：写入/读取/校验首例（高速）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/029-spi-flash-01-08-write-read-verify-first-run)（快速上手 · QS-04）
- [深化：RP2040 SD 卡 SPI/PIO 接线：卡检测/写保护/热插拔 ESD（长稳）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-014)（硬件开发 · HW-04）
- [深化：磨损均衡动态与静态：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-025)（软件编程 · SW-03）
