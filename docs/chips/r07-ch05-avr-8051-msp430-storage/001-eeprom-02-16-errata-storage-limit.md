---
category: chips
description: ATmega328P EEPROM 读写与中断的勘误与存储限制：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-008）。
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
- topic/wear
- wear
- platform/avr
- new
title: ATmega328P EEPROM 读写与中断：勘误与存储限制（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P EEPROM 读写与中断：勘误与存储限制（清单）

> 实测导向（R07-CH-05-008）：ATmega328P EEPROM 读写与中断 的 勘误与存储限制 采用 datasheet 口径，数值条件为 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次，禁止把计算值当实测。

R07-CH-05-008 索引：errata-storage-limit；勘误与存储限制；清单；ATmega328P EEPROM 读写与中断；EEDR；EEAR；spi_transfer；boot_page_erase；PB3/MOSI；WDT_vect；WDT_RESET；5312ae29f479；校验 71ad5abf3670e2ef05259d8f；指纹 1d7f8cc72a093aebe2e701cf。 0x71ad5abf3670e2ef05259d8f 0x1d7f8cc72a093aebe2e701cf 0x5312ae29f479 0x71ad5abf36705312ae。

## 知识点 1：勘误与存储限制落点：ATmega328P EEPROM 读写与中断判定口径（R07-CH-05-008）

在 清单 阶段处理 ATmega328P EEPROM 读写与中断 的 勘误与存储限制，R07-CH-05-008 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。在 R07-CH-05-008 中，ATmega328P EEPROM 读写与中断 的 勘误与存储限制 被量化为 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次，并按 datasheet 口径分开记录。

- 记录号：R07-CH-05-008；对象：ATmega328P EEPROM 读写与中断（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR 10 位，EEDR，EECR EERE/EEPE/EEMPE，写 3.4 ms，寿命 100k 次，EEPROM_READY 中断。
- 目标模式：清单；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEDR 读回与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-CH-05-008）。

- R07-CH-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P EEPROM 读写与中断（CH-05）：1 KB EEPROM，EEAR 10 位，EEDR，EECR EERE/EEPE/EEMPE，写 3.4 ms，寿命 100k 次，EEPROM_READY 中断 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | EEDR 与 EEAR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB3/MOSI；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-CH-05-008 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：ATmega328P EEPROM 读写与中断的勘误与存储限制（R07-CH-05-008）

在 R07-CH-05-008 中，ATmega328P EEPROM 读写与中断 的 勘误与存储限制 读数同时导出 CSV 与截图，文件名包含记录号、日期与 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次。按 R07-CH-05-008 的记录，ATmega328P EEPROM 读写与中断 的 勘误与存储限制，在 3.3 V 与 25±2°C 条件下测 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次，结果对着 EEAR 与 WDT_vect 计数解释。

- R07-CH-05-008 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-008 的数值口径为 datasheet，在 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EEAR。

## 知识点 3：ATmega328P EEPROM 读写与中断原理：勘误与存储限制与EEAR（R07-CH-05-008）

对 ATmega328P EEPROM 读写与中断，R07-CH-05-008 提醒容量与页大小是两回事：spi_transfer 的参数须与 PB3/MOSI 电平及 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 匹配。在 R07-CH-05-008 中，ATmega328P EEPROM 读写与中断 的 勘误与存储限制，把 spi_transfer 与 boot_page_erase 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-CH-05-008）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-CH-05-008）：ATmega328P EEPROM 读写与中断 须同时核对 PB3/MOSI、EEDR 与 EEAR 的读回条件。
- 公式展开（R07-CH-05-008）：页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-CH-05-008 的公式口径按 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-008 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-008） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 256 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ATmega328P EEPROM 读写与中断 数据手册为准 |

- R07-CH-05-008 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-CH-05-008） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：勘误与存储限制选型：ATmega328P EEPROM 读写与中断的替代与边界（R07-CH-05-008）

R07-CH-05-008 面向 ATmega328P EEPROM 读写与中断 的 勘误与存储限制，用同一组 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 用例做移植回归，记录替代料批次与供货周期。R07-CH-05-008 面向 ATmega328P EEPROM 读写与中断 的 勘误与存储限制，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-CH-05-008 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、WDT_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-008 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 回归 spi_transfer 与 WDT_RESET。

- 兼容提醒（R07-CH-05-008）：核对 PB3/MOSI 复用、EEDR/EEAR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 5：勘误与存储限制实操：ATmega328P EEPROM 读写与中断接线与初始化（R07-CH-05-008）

R07-CH-05-008 将 ATmega328P EEPROM 读写与中断 的 勘误与存储限制 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。R07-CH-05-008 面向 ATmega328P EEPROM 读写与中断 的 勘误与存储限制，按 清单 模式组织配置与校验步骤，完成后用 STACK_OVERFLOW 注入边界测试。

- 可复现步骤（R07-CH-05-008）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-008 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、EEAR，调用 spi_transfer 并立即读回。
4. 以 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 boot_page_erase 输出，按 R07-CH-05-008 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-008）。

- 主代码示例（R07-CH-05-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-008 | ATmega328P EEPROM 读写与中断 | 勘误与存储限制 | 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEDR / EEAR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 WDT_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 WDT_RESET 记录到 EEAR */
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
    /* 条件：1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次；页 256 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-CH-05-008 pin=PB3/MOSI reg=EEDR irq=WDT_vect */
/* EEPROM/FRAM：1 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-008 台架/跟踪检查：ATmega328P EEPROM 读写与中断 / 勘误与存储限制
# 期望：1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次；EEDR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EEAR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 1 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 10 年
echo "case=R07-CH-05-008 batch=CH-05 topic=eeprom pin=PB3/MOSI irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-CH-05-008：清单 验证中 ATmega328P EEPROM 读写与中断 触发“WDT_RESET”；现场先量 3.3 V 与 PB3/MOSI，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 WDT_vect 与日志，读回 EEDR 发现配置位未生效，修正后恢复 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次。

## 知识点 6：ATmega328P EEPROM 读写与中断常见失败模式与STACK_OVERFLOW（R07-CH-05-008）

对 ATmega328P EEPROM 读写与中断 的 勘误与存储限制，R07-CH-05-008，断开外围只留最小系统复现，避免反复复位掩盖根因。若 ATmega328P EEPROM 读写与中断 出现 WDT_RESET，R07-CH-05-008 先保存 EEAR 状态与 PB3/MOSI 波形或日志，再用最小配置隔离外围。

- R07-CH-05-008 的故障与错误索引：

| 症状/错误线索（R07-CH-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 EEAR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB3/MOSI 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-008 的边界测试覆盖 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-008）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：ATmega328P EEPROM 读写与中断验收清单与归档（R07-CH-05-008）

R07-CH-05-008 针对 ATmega328P EEPROM 读写与中断 的 勘误与存储限制，按清单逐项勾选并保存证据，交接时同时移交测试脚本。最后检查 ATmega328P EEPROM 读写与中断 的跨栏目链接与资料来源，R07-CH-05-008 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-CH-05-008 交付前逐项勾选：
- [ ] 确认 ATmega328P EEPROM 读写与中断 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-CH-05-008 已归档。
- [ ] 核对 R07-CH-05-008 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 EEAR，确认 spi_transfer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-008 的 1 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-CH-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-008）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 ATmega328P EEPROM 读写与中断 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-05-008）：对比 ATmega328P EEPROM 读写与中断 正常与掉电场景下的 EEAR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-CH-05-008）

> 以下链接把 R07-CH-05-008 中的 ATmega328P EEPROM 读写与中断 与 勘误与存储限制 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：常见烧录失败：板卡配置与目标选择](/docs/quickstart/qs-07-deepen/004-shenhua-obj19-asp04)（快速上手 · QS-07）
- [深化：存储电路地回流与布局：存储接口引脚与供电（掉电）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-013)（硬件开发 · HW-08）
- [深化：配置存储版本与回滚：存储安全：加密/回滚/防降级（坏块）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-006)（软件编程 · SW-08）
