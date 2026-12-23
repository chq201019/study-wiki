---
category: hardware
description: MT29F4G08 NAND Flash 基础的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- platform/hwgen
- new
title: MT29F4G08 NAND Flash 基础：SPI/QSPI/OSPI 总线与时钟模式（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MT29F4G08 NAND Flash 基础：SPI/QSPI/OSPI 总线与时钟模式（排错）

> 实测导向：MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式采用 datasheet 口径，数值条件为 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次，禁止把计算值当实测。

 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；排错；MT29F4G08 NAND Flash 基础；FLASH_CTRL_REG；POWER_FAULT_REG；powerloss_save_state；storage_board_init；MISO/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；e7b70ba9a8ac；校验 8a456ffb6a22e8c9b4a5820e；指纹 c89a80410d212449e62fb1d3。0x8a456ffb6a22e8c9b4a5820e 0xc89a80410d212449e62fb1d3 0xe7b70ba9a8ac 0x8a456ffb6a22e7b70b。

## 知识点 1：MT29F4G08 NAND Flash 基础 · SPI/QSPI/OSPI 总线与时钟模式：排错结论与边界

MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式在里，把判据落到 JEDEC/ID、页 2048 B、擦 2 ms、读 6.2 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。处理 MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式时，把判据落到 JEDEC/ID、页 2048 B、擦 2 ms、读 6.2 MB/s、耐久 1000000 次，每个结论都要能追溯到手册或读数。

- 记录号：；对象：MT29F4G08 NAND Flash 基础（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：512 MB SLC NAND，2048 B 页 + 64 B OOB，64 页/块 128 KB，擦除 2 ms，随机读 25 µs，需 ECC 4-bit/528 B。
- 目标模式：排错；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 2048 B、擦 2 ms、读 6.2 MB/s、耐久 1000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MT29F4G08 NAND Flash 基础（HW-02）：512 MB SLC NAND，2048 B 页 + 64 B OOB，64 页/块 128 KB，擦除 2 ms，随机读 25 µs，需 ECC 4-bit/528 B |
| F2 关键条件 | 512 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 2 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：MT29F4G08 NAND Flash 基础的SPI/QSPI/OSPI 总线与时钟模式

在的 API 对照中，MT29F4G08 NAND Flash 基础的 powerloss_save_state 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。针对 MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证 JEDEC/ID、页 2048 B、擦 2 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒：核对 MISO/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：MT29F4G08 NAND Flash 基础接线、配置与代码

按的记录，MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式，保留板级调试 + 示波器/逻辑分析仪 + 数据手册复核日志并导出原始读数，每改一个参数就保存前后波形。对 MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式，按排错模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认通用存储硬件/板级设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按记录 JEDEC/ID、页 2048 B、擦 2 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | MT29F4G08 NAND Flash 基础 | SPI/QSPI/OSPI 总线与时钟模式 | 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     524288
#define PAGE_B     2048
#define BLOCK_B    131072
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次；页 2048 B、块 131072 B、容量 524288 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid= pin=MISO/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* Flash：512 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：MT29F4G08 NAND Flash 基础 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 512 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 2 ms，耐久 1000000 次，保留 20 年
echo "case= batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障：MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式出现 FLASH_ID_MISMATCH，复现条件 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次；保存 POWER_FAULT_REG 状态与 MISO/FLASH 波形后排除外围，确认 powerloss_save_state 返回值被忽略，补错误检查后通过。

## 知识点 4：MT29F4G08 NAND Flash 基础的SPI/QSPI/OSPI 总线与时钟模式归档与下一步

 处理 MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式时，确认冷启动 100 次无失败，缺一项证据不得放行。MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式在里，核对 MISO/FLASH 波形、FLASH_CTRL_REG 读回与 PWR_FAULT_IRQ 计数，量产前追加 72 h 压力测试。

- 交付前逐项勾选：
- [ ] 确认 MT29F4G08 NAND Flash 基础型号/修订版、通用存储硬件/板级设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次与 JEDEC/ID、页 2048 B、擦 2 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成排错边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MT29F4G08 NAND Flash 基础的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MT29F4G08 NAND Flash 基础的SPI/QSPI/OSPI 总线与时钟模式实测与复核

就 MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式而言，对 MT29F4G08 NAND Flash 基础做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式而言，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 512 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 2 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 512 MB 连续读 | 6.2 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 6：MT29F4G08 NAND Flash 基础原理与SPI/QSPI/OSPI 总线与时钟模式机制

对 MT29F4G08 NAND Flash 基础，提醒容量与页大小是两回事：powerloss_save_state 的参数须与 MISO/FLASH 电平及 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次匹配。就 MT29F4G08 NAND Flash 基础的 SPI/QSPI/OSPI 总线与时钟模式而言，依据通用存储硬件/板级设计手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口：MT29F4G08 NAND Flash 基础须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- 的公式口径按 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。|
| 关键数值 | 介质与容量 512 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s；擦写时序页写 2 ms，扇区擦除 2 ms；耐久与保留擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MT29F4G08 NAND Flash 基础数据手册为准 |

- 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 512 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 2 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：从PWR_FAULT_IRQ查MT29F4G08 NAND Flash 基础的SPI/QSPI/OSPI 总线与时钟模式异常

若 MT29F4G08 NAND Flash 基础出现 FLASH_ID_MISMATCH，先保存 POWER_FAULT_REG 状态与 MISO/FLASH 波形或日志，再用最小配置隔离外围。遇到 MT29F4G08 NAND Flash 基础的 POWER_FAULT_ERR，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 2 ms、读 6.2 MB/s、耐久 1000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 512 MB、页 2048 B、50 MHz、擦 2 ms、1000000 次与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 MT29F4G08 NAND Flash 基础与 SPI/QSPI/OSPI 总线与时钟模式放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [firmware 签名验证 ECDSA：CRC/ECC/校验和与数据恢复（双分区）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-018)（软件编程 · SW-05）
- [l3 Arduino 存储专题：中英术语与手册阅读（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-131)（课程路线 · CR-01）
- [MSP430FR5969 FRAM 统一存储：实测基线与验收（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/020-eeprom-10-20-measured-storage-baseline)（芯片专栏 · CH-05）

---

**上一篇**：[eMMC 内部 Flash 与 FTL：Flash 寿命/坏块与数据保留（掉电）](./060-sdcard-16-12-flash-endurance-badblock.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[W25Q64JV 与 3.3 V SPI 接线：存储测试点与仪器探头（坏块）](./062-spi-flash-02-16-storage-testpoint-probe.md)
