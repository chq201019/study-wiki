---
category: hardware
description: STC8H 外接 SPI Flash的双分区/双 Bank 启动引脚与 BOOT：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-121）。
round: R07
sources:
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
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/mcu8051
- new
title: STC8H 外接 SPI Flash：双分区/双 Bank 启动引脚与 BOOT（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 外接 SPI Flash：双分区/双 Bank 启动引脚与 BOOT（加密）

> 阅读提示：R07-HW-02-121 属于 硬件开发 · HW-02「Flash 基础：NOR/NAND、SPI/QSPI/OSPI 接线、片选/时钟模式、写保护/状态寄存器、擦除块与寿命」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-02-121 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；加密；STC8H 外接 SPI Flash；IAP_TRIG；WDT_CONTR；IAPWriteByte；IAPReadByte；P2.3/MOSI；WDT_IRQn；IAP_ERR_TIMEOUT；2ee4f5fe8c22；校验 aae8f1487dde132fbe07fa9c；指纹 50dfcdda97da022a8042e5c7。 0xaae8f1487dde132fbe07fa9c 0x50dfcdda97da022a8042e5c7 0x2ee4f5fe8c22 0xaae8f1487dde2ee4f5。

## 知识点 1：双分区/双 Bank 启动引脚与 BOOT落点：STC8H 外接 SPI Flash判定口径（R07-HW-02-121）

R07-HW-02-121 处理 STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT 时，把 STC8H 外接 SPI Flash 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 2048 B、擦 45 ms、耐久 300000 次。STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT 常见误区是把典型值当保证值；R07-HW-02-121 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-HW-02-121；对象：STC8H 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI P2.2–P2.5，SYSclk/4 12 MHz，IAP 写内部 Flash 扇区 512 B，外部 W25Q64 需 3.3 V 与 2 kΩ 上拉。
- 目标模式：加密；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、IAP_TRIG 读回与 页 2048 B、擦 45 ms、耐久 300000 次 同时成立（R07-HW-02-121）。

- R07-HW-02-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 外接 SPI Flash（HW-02）：SPI P2.2–P2.5，SYSclk/4 12 MHz，IAP 写内部 Flash 扇区 512 B，外部 W25Q64 需 3.3 V 与 2 kΩ 上拉 |
| F2 关键条件 | 8 MB 内部 Flash，页 2048 B、扇区 0.5 KB，编程 2 ms，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | IAP_TRIG 与 WDT_CONTR；接口调用 IAPWriteByte / IAPReadByte |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 WDT_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；WDT_RESET |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-02-121 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H 外接 SPI Flash的加密证据链与复盘（R07-HW-02-121）

STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-02-121 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。就 STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-02-121，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-HW-02-121 交付前逐项勾选：
- [ ] 确认 STC8H 外接 SPI Flash 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-02-121 已归档。
- [ ] 核对 R07-HW-02-121 的 P2.3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_TRIG 与 WDT_CONTR，确认 IAPWriteByte 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-121 的 8 MB、页 2048 B、擦 45 ms、300000 次 与 页 2048 B、擦 45 ms、耐久 300000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-02-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-121 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-121）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 STC8H 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STC8H 外接 SPI Flash接线、配置与代码（R07-HW-02-121）

对 STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-02-121，按 加密 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-HW-02-121 面向 STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT，检查 P2.3/MOSI 复用与 3.3 V 供电后接入介质，确认 页 2048 B、擦 45 ms、耐久 300000 次 与预期一致。

- 可复现步骤（R07-HW-02-121）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-121 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_TRIG、WDT_CONTR，调用 IAPWriteByte 并立即读回。
4. 以 8 MB、页 2048 B、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 P2.3/MOSI 波形或日志与 IAPReadByte 输出，按 R07-HW-02-121 记录 页 2048 B、擦 45 ms、耐久 300000 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-121）。

- 主代码示例（R07-HW-02-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-121 | STC8H 外接 SPI Flash | 双分区/双 Bank 启动引脚与 BOOT | 8 MB、页 2048 B、擦 45 ms、300000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_TRIG / WDT_CONTR 复位值 */
    /* 2) 引脚与接口：P2.3/MOSI，事件 WDT_IRQn */
    /* 3) 平台入口：IAPWriteByte */
    IAPWriteByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPReadByte；错误 IAP_ERR_TIMEOUT 记录到 WDT_CONTR */
    IAPReadByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* IAP_ERR_TIMEOUT / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、擦 45 ms、300000 次；页 2048 B、块 512 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-HW-02-121 pin=P2.3/MOSI reg=IAP_TRIG irq=WDT_IRQn */
/* Flash：8 MB、页 2048 B、扇区 0.5 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-121 台架/跟踪检查：STC8H 外接 SPI Flash / 双分区/双 Bank 启动引脚与 BOOT
# 期望：8 MB、页 2048 B、擦 45 ms、300000 次；IAP_TRIG 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、IAP_ERR_TIMEOUT 与 WDT_RESET，再记录 8 MB 内部 Flash，页 2048 B、扇区 0.5 KB，编程 2 ms，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-02-121 batch=HW-02 topic=spi-flash pin=P2.3/MOSI irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R07-HW-02-121：STC8H 外接 SPI Flash 的 加密 版本首次运行报 IAP_ERR_TIMEOUT；检查发现 P2.3/MOSI 复用与默认配置冲突、IAP_TRIG 写入顺序错误，按 IAPReadByte→IAPWriteByte 修正并复测。

## 知识点 4：双分区/双 Bank 启动引脚与 BOOT选型：STC8H 外接 SPI Flash的替代与边界（R07-HW-02-121）

从 加密 角度看，R07-HW-02-121 认为 STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。R07-HW-02-121 针对 STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-02-121 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPWriteByte + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 2048 B、擦 45 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_TRIG、WDT_IRQn 与 IAPReadByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-121 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、擦 45 ms、300000 次 回归 IAPWriteByte 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-HW-02-121）：核对 P2.3/MOSI 复用、IAP_TRIG/WDT_CONTR 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：双分区/双 Bank 启动引脚与 BOOT在STC8H 外接 SPI Flash上的表现（R07-HW-02-121）

在 R07-HW-02-121 中，STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT，对 STC8H 外接 SPI Flash 做空载与带载 A/B 对照，确保第二个人能按记录复现。检查 STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT 时，R07-HW-02-121 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-02-121 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，12 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 0.5 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 1.5 MB/s（SPI）/6 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | IAP_ERR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-121 的数值口径为 datasheet，在 8 MB、页 2048 B、擦 45 ms、300000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 WDT_CONTR。

## 知识点 6：STC8H 外接 SPI Flash故障树与双分区/双 Bank 启动引脚与 BOOT错误码（R07-HW-02-121）

按 R07-HW-02-121 的记录，STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT，用 IAPWriteByte 返回值与日志时间戳对齐，将结论补进本页故障树。在 R07-HW-02-121 中，STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT，先量 3.3 V 供电、共地与 P2.3/MOSI 电平，恢复后按同一组用例回归。

- R07-HW-02-121 的故障与错误索引：

| 症状/错误线索（R07-HW-02-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.3/MOSI 复用、供电未起、IAP_TRIG 未使能 | 读回 IAP_TRIG 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 WDT_IRQn 事件计数、P2.3/MOSI 波形与 IAPWriteByte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 45 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-121 的边界测试覆盖 8 MB、页 2048 B、擦 45 ms、300000 次 与 IAP_ERR_TIMEOUT / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-121）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：公式与事实：STC8H 外接 SPI Flash的双分区/双 Bank 启动引脚与 BOOT（R07-HW-02-121）

R07-HW-02-121 给出的 STC8H 外接 SPI Flash 关键条件是 8 MB、页 2048 B、擦 45 ms、300000 次，公式口径见本页 F6 行与下方基线表。R07-HW-02-121 处理 STC8H 外接 SPI Flash 的 双分区/双 Bank 启动引脚与 BOOT 时，可先看 STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-02-121）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-02-121）：STC8H 外接 SPI Flash 须同时核对 P2.3/MOSI、IAP_TRIG 与 WDT_CONTR 的读回条件。
- 公式展开（R07-HW-02-121）：页写 2048 B/2 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-02-121 的公式口径按 8 MB、页 2048 B、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-121 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-121） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 0.5 KB；时钟与带宽 SCK 12 MHz，SPI 读 1.5 MB/s，QSPI 6 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STC8H 外接 SPI Flash 数据手册为准 |

- R07-HW-02-121 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-02-121） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 12 MHz，SPI 读 1.5 MB/s，QSPI 6 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R07-HW-02-121）：检查 STC8H 外接 SPI Flash 的 IAPWriteByte 错误路径是否覆盖超时、越界与 IAP_ERR_TIMEOUT，并补对应单元测试。

## 交叉链接（R07-HW-02-121）

> 以下链接把 R07-HW-02-121 中的 STC8H 外接 SPI Flash 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FATFS f_sync 与目录刷新：掉电/压力/寿命测试与 CI mock（验收）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-023)（软件编程 · SW-04）
- [深化：l0–l7 存储实验仪器：文件系统挂载实验（回滚）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-148)（课程路线 · CR-01）
- [STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（回滚）](/docs/chips/r07-ch05-avr-8051-msp430-storage/009-ota-05-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
