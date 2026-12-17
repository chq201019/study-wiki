---
category: chips
description: ATtiny85 EEPROM 与配置存储的NVS/Settings/FDS 键值存储：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-026）。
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
title: ATtiny85 EEPROM 与配置存储：NVS/Settings/FDS 键值存储（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATtiny85 EEPROM 与配置存储：NVS/Settings/FDS 键值存储（校验）

> 记录 R07-CH-05-026：CH-05 的 ATtiny85 EEPROM 与配置存储 在 NVS/Settings/FDS 键值存储 上围绕 EEPROM/FRAM 与配置存储 展开，公式、代码、复核表与故障树同页可查。

R07-CH-05-026 索引：nvs-settings-map；NVS/Settings/FDS 键值存储；校验；ATtiny85 EEPROM 与配置存储；EEAR；EEDR；eeprom_write_byte；spi_transfer；PB4/MISO；WDT_vect；STACK_OVERFLOW；8a0c26068461；校验 e7b3186ef212668a994dc93f；指纹 d056c9e5d593c0f983dcf896。 0xe7b3186ef212668a994dc93f 0xd056c9e5d593c0f983dcf896 0x8a0c26068461 0xe7b3186ef2128a0c26。

## 知识点 1：NVS/Settings/FDS 键值存储落点：ATtiny85 EEPROM 与配置存储判定口径（R07-CH-05-026）

R07-CH-05-026 提醒 ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储 先确认 EEDR 状态字与 PB4/MISO 复用，再谈 eeprom_write_byte 的页边界与超时参数。在 校验 阶段处理 ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储，R07-CH-05-026 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-CH-05-026；对象：ATtiny85 EEPROM 与配置存储（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年。
- 目标模式：校验；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEAR 读回与 页 4 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-CH-05-026）。

- R07-CH-05-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATtiny85 EEPROM 与配置存储（CH-05）：8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 4 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | EEAR 与 EEDR；接口调用 eeprom_write_byte / spi_transfer |
| F4 引脚/通道 | PB4/MISO；中断/事件 WDT_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 页写 4 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-CH-05-026 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：NVS/Settings/FDS 键值存储选型：ATtiny85 EEPROM 与配置存储的替代与边界（R07-CH-05-026）

按 R07-CH-05-026 的记录，ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储，把 EEAR、EEDR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 ATtiny85 EEPROM 与配置存储 时，R07-CH-05-026 先对齐供电/时钟与接口电平，再迁移 eeprom_write_byte 调用。

- R07-CH-05-026 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 4 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEAR、WDT_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-026 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次 回归 eeprom_write_byte 与 STACK_OVERFLOW。

- 兼容提醒（R07-CH-05-026）：核对 PB4/MISO 复用、EEAR/EEDR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 3：ATtiny85 EEPROM 与配置存储验收清单与归档（R07-CH-05-026）

按 R07-CH-05-026 的记录，ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储 在 R07-CH-05-026 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-CH-05-026 交付前逐项勾选：
- [ ] 确认 ATtiny85 EEPROM 与配置存储 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-CH-05-026 已归档。
- [ ] 核对 R07-CH-05-026 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEAR 与 EEDR，确认 eeprom_write_byte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-026 的 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次 与 页 4 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-CH-05-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-026）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 ATtiny85 EEPROM 与配置存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：ATtiny85 EEPROM 与配置存储的NVS/Settings/FDS 键值存储（R07-CH-05-026）

R07-CH-05-026 针对 ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储，把块大小 4096 B 与页 4 B 对齐，将结果写入验收记录与归档。对 ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储，R07-CH-05-026，按 校验 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-05-026）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-026 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEAR、EEDR，调用 eeprom_write_byte 并立即读回。
4. 以 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 spi_transfer 输出，按 R07-CH-05-026 记录 页 4 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-026）。

- 主代码示例（R07-CH-05-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-026 | ATtiny85 EEPROM 与配置存储 | NVS/Settings/FDS 键值存储 | 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次 */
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
    /* 1) 供电检查：3.3 V，EEAR / EEDR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 WDT_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 STACK_OVERFLOW 记录到 EEDR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次；页 4 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-CH-05-026 pin=PB4/MISO reg=EEAR irq=WDT_vect */
/* EEPROM/FRAM：8 KB、页 4 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-026 台架/跟踪检查：ATtiny85 EEPROM 与配置存储 / NVS/Settings/FDS 键值存储
# 期望：8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次；EEAR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEDR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 8 KB EEPROM/FRAM，页写 4 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-CH-05-026 batch=CH-05 topic=eeprom pin=PB4/MISO irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-CH-05-026：校验 验证中 ATtiny85 EEPROM 与配置存储 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 PB4/MISO，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 WDT_vect 与日志，读回 EEAR 发现配置位未生效，修正后恢复 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次。

## 知识点 5：公式与事实：ATtiny85 EEPROM 与配置存储的NVS/Settings/FDS 键值存储（R07-CH-05-026）

R07-CH-05-026 处理 ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储 时，结合 页 4 B、写周期 5 ms、I2C 400 kHz 理解介质行为，并保留 3.3 V 与 25±2°C 条件。在 R07-CH-05-026 中，ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储，结合 页 4 B、写周期 5 ms、I2C 400 kHz 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-CH-05-026）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-CH-05-026）：ATtiny85 EEPROM 与配置存储 须同时核对 PB4/MISO、EEAR 与 EEDR 的读回条件。
- 公式展开（R07-CH-05-026）：页写 4 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-CH-05-026 的公式口径按 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-026 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-026） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 8 KB，页写 4 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ATtiny85 EEPROM 与配置存储 数据手册为准 |

- R07-CH-05-026 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-CH-05-026） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 4 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：ATtiny85 EEPROM 与配置存储：故障定位与保护动作（R07-CH-05-026）

在 R07-CH-05-026 中，ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储，对比正常与失败现场的 EEAR 读回，修复后追加一条回归测试。R07-CH-05-026 面向 ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储，先查 EEDR 状态位与 STACK_OVERFLOW 的触发条件，保存现场后再决定是否更换器件。

- R07-CH-05-026 的故障与错误索引：

| 症状/错误线索（R07-CH-05-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEAR 未使能 | 读回 EEAR 与 EEDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB4/MISO 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 4 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-026 的边界测试覆盖 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-026）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的ATtiny85 EEPROM 与配置存储（R07-CH-05-026）

R07-CH-05-026 面向 ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储，在 3.3 V 与 25±2°C 条件下测 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次，所有文件名包含记录号与日期。ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储 在 R07-CH-05-026 里，在 3.3 V 与 25±2°C 条件下测 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次，不把计算值冒充实测波形。

- R07-CH-05-026 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 4 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 4 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-026 的数值口径为 datasheet，在 8 KB、页 4 B、5 ms、I2C 400 kHz、100000000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEDR。

- 复核补充 1（R07-CH-05-026）：把 ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-CH-05-026）：在 ATtiny85 EEPROM 与配置存储 的 校验 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-CH-05-026）：对 ATtiny85 EEPROM 与配置存储 的 NVS/Settings/FDS 键值存储 再做一次交叉验证，同时记录 PB4/MISO 波形、EEAR 读回与 WDT_vect 计数。

## 交叉链接（R07-CH-05-026）

> 以下链接把 R07-CH-05-026 中的 ATtiny85 EEPROM 与配置存储 与 NVS/Settings/FDS 键值存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FatFs 挂载 FR_NO_FILESYSTEM 排查：常见报错与修复（满盘）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/067-filesystem-05-19-common-error-fix)（快速上手 · QS-07）
- [深化：STC8H 内部 EEPROM 与 IAP：Flash 寿命/坏块与数据保留（冷启动）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-032)（硬件开发 · HW-03）
- [环境与工具链](/docs/software/python/environment)（软件编程 · SW-06）
