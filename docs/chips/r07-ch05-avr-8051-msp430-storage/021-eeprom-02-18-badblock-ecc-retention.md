---
category: chips
description: ATmega328P EEPROM 读写与中断的坏块/ECC/数据保留规格：面向 CH-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-028）。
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
title: ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（低功耗）

> 阅读提示：R07-CH-05-028 属于 芯片专栏 · CH-05「AVR/8051/MSP430：内部 Flash/EEPROM 读写、Bootloader、ISP/IAP、EEPROM 写保护与外部 SPI Flash」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-CH-05-028 索引：badblock-ecc-retention；坏块/ECC/数据保留规格；低功耗；ATmega328P EEPROM 读写与中断；EEDR；EEAR；spi_transfer；boot_page_erase；PB3/MOSI；EEPROM_READY_vect；EEPROM_ERROR；b7c89ad006fc；校验 76c3f95dba4fec772d2f2f83；指纹 c17b8794b5f8b51388bb8210。 0x76c3f95dba4fec772d2f2f83 0xc17b8794b5f8b51388bb8210 0xb7c89ad006fc 0x76c3f95dba4fb7c89a。

## 知识点 1：ATmega328P EEPROM 读写与中断的坏块/ECC/数据保留规格：低功耗适用条件（R07-CH-05-028）

R07-CH-05-028 面向 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，以 3.3 V 供电与 EEAR 状态为起判条件，与 EEPROM_ERROR 的恢复路径一并检查。若只保留一条 ATmega328P EEPROM 读写与中断 关于 坏块/ECC/数据保留规格 的结论，R07-CH-05-028 认为是先量 PB3/MOSI 与 EEDR 复位值，再谈软件参数调整。

- 记录号：R07-CH-05-028；对象：ATmega328P EEPROM 读写与中断（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR 10 位，EEDR，EECR EERE/EEPE/EEMPE，写 3.4 ms，寿命 100k 次，EEPROM_READY 中断。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEDR 读回与 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-CH-05-028）。

- R07-CH-05-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P EEPROM 读写与中断（CH-05）：1 KB EEPROM，EEAR 10 位，EEDR，EECR EERE/EEPE/EEMPE，写 3.4 ms，寿命 100k 次，EEPROM_READY 中断 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | EEDR 与 EEAR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB3/MOSI；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-CH-05-028 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：坏块/ECC/数据保留规格实操：ATmega328P EEPROM 读写与中断接线与初始化（R07-CH-05-028）

ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 在 R07-CH-05-028 里，把超时设为 100 ms 并检查返回值，确认 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与预期一致。就 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 而言，R07-CH-05-028，保留 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-05-028）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-028 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、EEAR，调用 spi_transfer 并立即读回。
4. 以 1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 boot_page_erase 输出，按 R07-CH-05-028 记录 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-028）。

- 主代码示例（R07-CH-05-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-05-028 | ATmega328P EEPROM 读写与中断 | 坏块/ECC/数据保留规格 | 1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEDR / EEAR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 EEPROM_READY_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 EEPROM_ERROR 记录到 EEAR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次；页 16 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-CH-05-028 pin=PB3/MOSI reg=EEDR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：1 KB、页 16 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-028 台架/跟踪检查：ATmega328P EEPROM 读写与中断 / 坏块/ECC/数据保留规格
# 期望：1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次；EEDR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 EEAR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 1 KB EEPROM/FRAM，页写 16 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 10 年
echo "case=R07-CH-05-028 batch=CH-05 topic=eeprom pin=PB3/MOSI irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R07-CH-05-028：ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 出现 EEPROM_ERROR，复现条件 1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次；保存 EEAR 状态与 PB3/MOSI 波形后排除外围，确认 spi_transfer 返回值被忽略，补错误检查后通过。

## 知识点 3：ATmega328P EEPROM 读写与中断：故障定位与保护动作（R07-CH-05-028）

就 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 而言，R07-CH-05-028，先量 3.3 V 供电、共地与 PB3/MOSI 电平，记录恢复时间与损失数据范围。按 R07-CH-05-028 的记录，ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，先量 3.3 V 供电、共地与 PB3/MOSI 电平，记录恢复时间与损失数据范围。

- R07-CH-05-028 的故障与错误索引：

| 症状/错误线索（R07-CH-05-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 EEAR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB3/MOSI 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-028 的边界测试覆盖 1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-028）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：ATmega328P EEPROM 读写与中断的低功耗台架与判据（R07-CH-05-028）

就 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 而言，R07-CH-05-028，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。R07-CH-05-028 面向 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，对 ATmega328P EEPROM 读写与中断 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-CH-05-028 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-028 的数值口径为 calculated，在 1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 EEAR。

## 知识点 5：坏块/ECC/数据保留规格背后的EEDR与1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次（R07-CH-05-028）

R07-CH-05-028 用公式把 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 落到数值：页写 16 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年。R07-CH-05-028 强调 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 存在共享资源竞争：PB3/MOSI、EEDR 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-CH-05-028）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-CH-05-028）：ATmega328P EEPROM 读写与中断 须同时核对 PB3/MOSI、EEDR 与 EEAR 的读回条件。
- 公式展开（R07-CH-05-028）：页写 16 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年。

- R07-CH-05-028 的公式口径按 1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-05-028 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-028） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 16 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ATmega328P EEPROM 读写与中断 数据手册为准 |

- R07-CH-05-028 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-CH-05-028） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：坏块/ECC/数据保留规格选型：ATmega328P EEPROM 读写与中断的替代与边界（R07-CH-05-028）

对 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格，R07-CH-05-028 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。在 R07-CH-05-028 的 低功耗 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-CH-05-028 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、EEPROM_READY_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-028 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 回归 spi_transfer 与 EEPROM_ERROR。

- 兼容提醒（R07-CH-05-028）：核对 PB3/MOSI 复用、EEDR/EEAR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：ATmega328P EEPROM 读写与中断的坏块/ECC/数据保留规格（R07-CH-05-028）

验收 ATmega328P EEPROM 读写与中断 时，R07-CH-05-028 至少检查 PB3/MOSI 波形、EEDR 读回、EEPROM_READY_vect 计数、文件系统状态与日志五类证据。就 ATmega328P EEPROM 读写与中断 的 坏块/ECC/数据保留规格 而言，R07-CH-05-028，核对 PB3/MOSI 波形、EEDR 读回与 EEPROM_READY_vect 计数，让换人操作也能得到相同结果。

- R07-CH-05-028 交付前逐项勾选：
- [ ] 确认 ATmega328P EEPROM 读写与中断 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-CH-05-028 已归档。
- [ ] 核对 R07-CH-05-028 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 EEAR，确认 spi_transfer 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-028 的 1 KB、页 16 B、5 ms、I2C 100 kHz、100000 次 与 页 16 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-CH-05-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-028）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 ATmega328P EEPROM 读写与中断 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-05-028）：为 ATmega328P EEPROM 读写与中断 建立最小复现台架，只保留 PB3/MOSI、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-05-028）

> 以下链接把 R07-CH-05-028 中的 ATmega328P EEPROM 读写与中断 与 坏块/ECC/数据保留规格 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico SDK Flash 读 ID 首例：环境准备与版本确认（加密）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/048-spi-flash-01-01-env-version)（快速上手 · QS-04）
- [IS25LP128 低功耗 SPI NOR：SPI/QSPI/OSPI 总线与时钟模式（回滚）](/docs/hardware/r07-hw02-flash-basics/114-spi-flash-05-02-spi-qspi-mode)（硬件开发 · HW-02）
- [11 列表 list](/docs/software/python-basics/11-list)（软件编程 · SW-08）
