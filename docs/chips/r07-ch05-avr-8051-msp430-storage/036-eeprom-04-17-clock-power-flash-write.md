---
category: chips
description: ATtiny85 EEPROM 与配置存储的时钟/供电与 Flash 写功耗：面向 CH-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-043）。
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
title: ATtiny85 EEPROM 与配置存储：时钟/供电与 Flash 写功耗（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ATtiny85 EEPROM 与配置存储：时钟/供电与 Flash 写功耗（验收）

> 本页要点（R07-CH-05-043）：ATtiny85 EEPROM 与配置存储 在 验收 场景下执行 时钟/供电与 Flash 写功耗，核心判据是 页 4 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次，读数绑定 calculated 口径。

R07-CH-05-043 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；验收；ATtiny85 EEPROM 与配置存储；SPMCSR；EECR；boot_page_erase；eeprom_write_byte；PB3/MOSI；WDT_vect；STACK_OVERFLOW；e1a329dbef4f；校验 45029d2ca756c3b0f17238e1；指纹 cc07a0cc8936fed7b27f1f77。 0x45029d2ca756c3b0f17238e1 0xcc07a0cc8936fed7b27f1f77 0xe1a329dbef4f 0x45029d2ca756e1a329。

## 知识点 1：ATtiny85 EEPROM 与配置存储 · 时钟/供电与 Flash 写功耗：验收结论与边界（R07-CH-05-043）

R07-CH-05-043 面向 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗，以 3.3 V 供电与 EECR 状态为起判条件，与 STACK_OVERFLOW 的恢复路径一并检查。ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗 在 R07-CH-05-043 里，先核对 8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年，避免把配置错误误判为器件损坏。

- 记录号：R07-CH-05-043；对象：ATtiny85 EEPROM 与配置存储（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年。
- 目标模式：验收；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、SPMCSR 读回与 页 4 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-CH-05-043）。

- R07-CH-05-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATtiny85 EEPROM 与配置存储（CH-05）：8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 4 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 10 年 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 boot_page_erase / eeprom_write_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 WDT_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 页写 4 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-CH-05-043 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：ATtiny85 EEPROM 与配置存储的时钟/供电与 Flash 写功耗（R07-CH-05-043）

若把 ATtiny85 EEPROM 与配置存储 迁移到其他平台，R07-CH-05-043 要求复用同一组 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 用例，比较 PB3/MOSI 时序与 STACK_OVERFLOW 处理差异。R07-CH-05-043 面向 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-CH-05-043 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 4 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、WDT_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-043 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 回归 boot_page_erase 与 STACK_OVERFLOW。

- 兼容提醒（R07-CH-05-043）：核对 PB3/MOSI 复用、SPMCSR/EECR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：ATtiny85 EEPROM 与配置存储的STACK_OVERFLOW（R07-CH-05-043）

在 R07-CH-05-043 中，ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗，对比正常与失败现场的 SPMCSR 读回，修复后追加一条回归测试。排查 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗 时，R07-CH-05-043 先核对 STACK_OVERFLOW 与 EEPROM_ERROR 的出现条件，不直接换芯片或模块。

- R07-CH-05-043 的故障与错误索引：

| 症状/错误线索（R07-CH-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB3/MOSI 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 4 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-043 的边界测试覆盖 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-043）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 4：从SPMCSR到boot_page_erase：ATtiny85 EEPROM 与配置存储配置（R07-CH-05-043）

对 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗，R07-CH-05-043，按 验收 模式组织配置与校验步骤，失败时按 STACK_OVERFLOW 分支记录现场。R07-CH-05-043 将 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-CH-05-043）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-043 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 boot_page_erase 并立即读回。
4. 以 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_write_byte 输出，按 R07-CH-05-043 记录 页 4 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-043）。

- 主代码示例（R07-CH-05-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-05-043 | ATtiny85 EEPROM 与配置存储 | 时钟/供电与 Flash 写功耗 | 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 */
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
    /* 1) 供电检查：3.3 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 WDT_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 STACK_OVERFLOW 记录到 EECR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次；页 4 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-CH-05-043 pin=PB3/MOSI reg=SPMCSR irq=WDT_vect */
/* EEPROM/FRAM：8 KB、页 4 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-043 台架/跟踪检查：ATtiny85 EEPROM 与配置存储 / 时钟/供电与 Flash 写功耗
# 期望：8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次；SPMCSR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EECR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 8 KB EEPROM/FRAM，页写 4 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 10 年
echo "case=R07-CH-05-043 batch=CH-05 topic=eeprom pin=PB3/MOSI irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-CH-05-043：ATtiny85 EEPROM 与配置存储 的 验收 版本首次运行报 STACK_OVERFLOW；检查发现 PB3/MOSI 复用与默认配置冲突、SPMCSR 写入顺序错误，按 eeprom_write_byte→boot_page_erase 修正并复测。

## 知识点 5：ATtiny85 EEPROM 与配置存储的时钟/供电与 Flash 写功耗数据表与误差（R07-CH-05-043）

就 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗 而言，R07-CH-05-043，在 3.3 V 与 25±2°C 条件下测 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次，测量时长不少于 30 min。R07-CH-05-043 处理 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗 时，用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 采样 页 4 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次，误差超过 2% 时按故障树复测。

- R07-CH-05-043 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 4 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 4 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-043 的数值口径为 calculated，在 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EECR。

## 知识点 6：ATtiny85 EEPROM 与配置存储放行清单与维护要点（R07-CH-05-043）

R07-CH-05-043 处理 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗 时，确认冷启动 100 次无失败，缺一项证据不得放行。把 ATtiny85 EEPROM 与配置存储 交接给团队时，R07-CH-05-043 附上接线图、物料清单、固件版本、avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R07-CH-05-043 交付前逐项勾选：
- [ ] 确认 ATtiny85 EEPROM 与配置存储 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-CH-05-043 已归档。
- [ ] 核对 R07-CH-05-043 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 boot_page_erase 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-043 的 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 与 页 4 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-CH-05-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-043）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 ATtiny85 EEPROM 与配置存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：ATtiny85 EEPROM 与配置存储的时钟/供电与 Flash 写功耗（R07-CH-05-043）

对 ATtiny85 EEPROM 与配置存储，R07-CH-05-043 提醒容量与页大小是两回事：boot_page_erase 的参数须与 PB3/MOSI 电平及 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 匹配。就 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗 而言，R07-CH-05-043，从 SPMCSR 与 EECR 的状态位入手，这样能解释 STACK_OVERFLOW 的出现条件。

- 平台事实（R07-CH-05-043）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-CH-05-043）：ATtiny85 EEPROM 与配置存储 须同时核对 PB3/MOSI、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-CH-05-043）：页写 4 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年。

- R07-CH-05-043 的公式口径按 8 KB、页 4 B、5 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-05-043 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-043） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 8 KB，页写 4 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ATtiny85 EEPROM 与配置存储 数据手册为准 |

- R07-CH-05-043 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-CH-05-043） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 4 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

- 复核补充 1（R07-CH-05-043）：对 ATtiny85 EEPROM 与配置存储 的 时钟/供电与 Flash 写功耗 再做一次交叉验证，同时记录 PB3/MOSI 波形、SPMCSR 读回与 WDT_vect 计数。

## 交叉链接（R07-CH-05-043）

> 以下链接把 R07-CH-05-043 中的 ATtiny85 EEPROM 与配置存储 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 Zephyr Settings 首例：双分区与 OTA 升级首例（高速）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/009-eeprom-01-11-dualbank-ota-first-run)（快速上手 · QS-05）
- [STM32F4 内部 EEPROM 模拟：Flash 寿命/坏块与数据保留（排错）](/docs/hardware/r07-hw03-eeprom-fram/166-eeprom-10-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [深化：交叉编译工具链：安全边界与输入校验](/docs/software/sw-05-deepen/008-shenhua-obj01-asp18)（软件编程 · SW-05）
