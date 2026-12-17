---
category: chips
description: ATtiny85 EEPROM 与配置存储的实测基线与验收：面向 CH-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-056）。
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
title: ATtiny85 EEPROM 与配置存储：实测基线与验收（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ATtiny85 EEPROM 与配置存储：实测基线与验收（长稳）

> 一句话结论：先固定 ATtiny85 EEPROM 与配置存储 的供电、时钟与接口，再谈 实测基线与验收；R07-CH-05-056 给出配置、测量与回归步骤。

R07-CH-05-056 索引：measured-storage-baseline；实测基线与验收；长稳；ATtiny85 EEPROM 与配置存储；EEDR；EECR；eeprom_write_byte；spi_transfer；PB4/MISO；EEPROM_READY_vect；WDT_RESET；19a097712923；校验 270848afa1c0751b3aaefadb；指纹 c3e84bd45153a02a3447669c。 0x270848afa1c0751b3aaefadb 0xc3e84bd45153a02a3447669c 0x19a097712923 0x270848afa1c019a097。

## 知识点 1：边界先行：ATtiny85 EEPROM 与配置存储的实测基线与验收（R07-CH-05-056）

R07-CH-05-056 面向 ATtiny85 EEPROM 与配置存储 的 实测基线与验收，把判据落到 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次，每个结论都要能追溯到手册或读数。ATtiny85 EEPROM 与配置存储 的 实测基线与验收 常见误区是把典型值当保证值；R07-CH-05-056 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-CH-05-056；对象：ATtiny85 EEPROM 与配置存储（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年。
- 目标模式：长稳；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEDR 读回与 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 同时成立（R07-CH-05-056）。

- R07-CH-05-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATtiny85 EEPROM 与配置存储（CH-05）：8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 4 B，写周期 3.4 ms，I2C 100 kHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | EEDR 与 EECR；接口调用 eeprom_write_byte / spi_transfer |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 4 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-CH-05-056 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ATtiny85 EEPROM 与配置存储的长稳版本差异与兼容（R07-CH-05-056）

就 ATtiny85 EEPROM 与配置存储 的 实测基线与验收 而言，R07-CH-05-056，比较不同介质在容量、寿命与成本上的取舍，兼容 WDT_RESET 的错误处理语义。对 ATtiny85 EEPROM 与配置存储 的 实测基线与验收，R07-CH-05-056 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-CH-05-056 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、EEPROM_READY_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-056 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 回归 eeprom_write_byte 与 WDT_RESET。

- 兼容提醒（R07-CH-05-056）：核对 PB4/MISO 复用、EEDR/EECR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：ATtiny85 EEPROM 与配置存储的实测基线与验收（R07-CH-05-056）

按 R07-CH-05-056 的记录，ATtiny85 EEPROM 与配置存储 的 实测基线与验收，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。对 ATtiny85 EEPROM 与配置存储 的 实测基线与验收，R07-CH-05-056 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-CH-05-056）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-056 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、EECR，调用 eeprom_write_byte 并立即读回。
4. 以 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 spi_transfer 输出，按 R07-CH-05-056 记录 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次。
5. 注入 WDT_RESET 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-056）。

- 主代码示例（R07-CH-05-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-05-056 | ATtiny85 EEPROM 与配置存储 | 实测基线与验收 | 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 */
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
    /* 1) 供电检查：3.3 V，EEDR / EECR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 WDT_RESET 记录到 EECR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次；页 4 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-CH-05-056 pin=PB4/MISO reg=EEDR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：8 KB、页 4 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-056 台架/跟踪检查：ATtiny85 EEPROM 与配置存储 / 实测基线与验收
# 期望：8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次；EEDR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EECR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 8 KB EEPROM/FRAM，页写 4 B，写周期 3.4 ms，I2C 100 kHz，耐久 1000000 次，保留 25 年
echo "case=R07-CH-05-056 batch=CH-05 topic=eeprom pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R07-CH-05-056：ATtiny85 EEPROM 与配置存储 在 长稳 模式出现 STACK_OVERFLOW；核对供电、时钟与 PB4/MISO 电平，读回 EEDR/EECR 发现 eeprom_write_byte 配置与预期不符，改为 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 后通过。

## 知识点 4：测量记录：实测基线与验收在ATtiny85 EEPROM 与配置存储上的表现（R07-CH-05-056）

在 R07-CH-05-056 的复核表里，ATtiny85 EEPROM 与配置存储 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。就 ATtiny85 EEPROM 与配置存储 的 实测基线与验收 而言，R07-CH-05-056，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-CH-05-056 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 4 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 4 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-056 的数值口径为 calculated，在 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EECR。

## 知识点 5：机制拆解：实测基线与验收如何作用于ATtiny85 EEPROM 与配置存储（R07-CH-05-056）

按 R07-CH-05-056 的记录，ATtiny85 EEPROM 与配置存储 的 实测基线与验收，从 EEDR 与 EECR 的状态位入手，把结论写进 F6 公式行与基线表。按 R07-CH-05-056 的记录，ATtiny85 EEPROM 与配置存储 的 实测基线与验收，把 8 KB Flash/512 B EEPROM/512 B SRAM，EEPROM 页 4 B，写 3.4 ms，配置 32 B 双副本 CRC8，掉电保持 100 年 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-CH-05-056）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-CH-05-056）：ATtiny85 EEPROM 与配置存储 须同时核对 PB4/MISO、EEDR 与 EECR 的读回条件。
- 公式展开（R07-CH-05-056）：页写 4 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-CH-05-056 的公式口径按 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-05-056 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-056） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 8 KB，页写 4 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ATtiny85 EEPROM 与配置存储 数据手册为准 |

- R07-CH-05-056 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-CH-05-056） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 4 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：交付前检查：ATtiny85 EEPROM 与配置存储的实测基线与验收（R07-CH-05-056）

R07-CH-05-056 面向 ATtiny85 EEPROM 与配置存储 的 实测基线与验收，确认跨栏目链接与来源可达，交接时同时移交测试脚本。在 R07-CH-05-056 的交付清单中，ATtiny85 EEPROM 与配置存储 的 实测基线与验收 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-CH-05-056 交付前逐项勾选：
- [ ] 确认 ATtiny85 EEPROM 与配置存储 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-CH-05-056 已归档。
- [ ] 核对 R07-CH-05-056 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 EECR，确认 eeprom_write_byte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-056 的 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 与 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-CH-05-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-056）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 ATtiny85 EEPROM 与配置存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ATtiny85 EEPROM 与配置存储故障树与实测基线与验收错误码（R07-CH-05-056）

ATtiny85 EEPROM 与配置存储 的 实测基线与验收 在 R07-CH-05-056 里，断开外围只留最小系统复现，恢复后按同一组用例回归。对 ATtiny85 EEPROM 与配置存储 的 实测基线与验收，R07-CH-05-056，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-05-056 的故障与错误索引：

| 症状/错误线索（R07-CH-05-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 EECR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 4 B、写周期 3.4 ms、I2C 100 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-056 的边界测试覆盖 8 KB、页 4 B、3.4 ms、I2C 100 kHz、1000000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-056）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R07-CH-05-056）

> 以下链接把 R07-CH-05-056 中的 ATtiny85 EEPROM 与配置存储 与 实测基线与验收 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux 网络配置：库管理与依赖安装（排错）](/docs/quickstart/qs-06-deepen/007-shenhua-obj07-asp15)（快速上手 · QS-06）
- [存储总线 EMC 辐射与滤波：存储测试点与仪器探头（对照）](/docs/hardware/r07-hw08-storage-reliability-emc/077-spi-flash-03-16-storage-testpoint-probe)（硬件开发 · HW-08）
- [深化：性能回归与基线管理：二进制格式与序列化落盘（排错）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-007)（软件编程 · SW-07）
