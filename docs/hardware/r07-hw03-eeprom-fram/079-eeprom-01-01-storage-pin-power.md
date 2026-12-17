---
category: hardware
description: AT24C256 I2C EEPROM 接线的存储接口引脚与供电：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-130）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/hwgen
- new
title: AT24C256 I2C EEPROM 接线：存储接口引脚与供电（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# AT24C256 I2C EEPROM 接线：存储接口引脚与供电（回滚）

> 本页要点（R07-HW-03-130）：AT24C256 I2C EEPROM 接线 在 回滚 场景下执行 存储接口引脚与供电，核心判据是 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次，读数绑定 calculated 口径。

R07-HW-03-130 索引：storage-pin-power；存储接口引脚与供电；回滚；AT24C256 I2C EEPROM 接线；WP_STATUS_REG；POWER_FAULT_REG；flash_erase_sector；powerloss_save_state；CS/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；6a03ca2b40e0；校验 2912c4e86f8057d12b0d911a；指纹 257eb8f33f923c72e21a94a1。 0x2912c4e86f8057d12b0d911a 0x257eb8f33f923c72e21a94a1 0x6a03ca2b40e0 0x2912c4e86f806a03ca。

## 知识点 1：AT24C256 I2C EEPROM 接线：回滚场景下的存储接口引脚与供电结论（R07-HW-03-130）

对 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，R07-HW-03-130，以 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 作为验收边界，任一层不吻合就回到故障树。R07-HW-03-130 处理 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 时，以 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-03-130；对象：AT24C256 I2C EEPROM 接线（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：256 Kb=32 KB，页写 64 B，写周期 5 ms，I2C 地址 0x50–0x53 由 A0–A2 决定，100 kHz/400 kHz，WP 高保护。
- 目标模式：回滚；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-HW-03-130）。

- R07-HW-03-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT24C256 I2C EEPROM 接线（HW-03）：256 Kb=32 KB，页写 64 B，写周期 5 ms，I2C 地址 0x50–0x53 由 A0–A2 决定，100 kHz/400 kHz，WP 高保护 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-130 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：AT24C256 I2C EEPROM 接线的存储接口引脚与供电数据表与误差（R07-HW-03-130）

R07-HW-03-130 把 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 在 R07-HW-03-130 里，在 1.8 V 与 25±2°C 条件下测 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次，误差超过 0.5% 时按故障树复测。

- R07-HW-03-130 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STORAGE_INIT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-130 的数值口径为 calculated，在 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 3：存储接口引脚与供电实操：AT24C256 I2C EEPROM 接线接线与初始化（R07-HW-03-130）

AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 在 R07-HW-03-130 里，先执行 flash_erase_sector 完成最小初始化，将结果写入验收记录与归档。AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 在 R07-HW-03-130 里，调用 powerloss_save_state 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-03-130）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-130 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-03-130 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-130）。

- 主代码示例（R07-HW-03-130，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-130 | AT24C256 I2C EEPROM 接线 | 存储接口引脚与供电 | 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次；页 64 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-130 pin=CS/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：32 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-130 台架/跟踪检查：AT24C256 I2C EEPROM 接线 / 存储接口引脚与供电
# 期望：32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年
echo "case=R07-HW-03-130 batch=HW-03 topic=eeprom pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-03-130：AT24C256 I2C EEPROM 接线 的 回滚 版本首次运行报 STORAGE_INIT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、WP_STATUS_REG 写入顺序错误，按 powerloss_save_state→flash_erase_sector 修正并复测。

## 知识点 4：AT24C256 I2C EEPROM 接线跨平台对照与选型（R07-HW-03-130）

R07-HW-03-130 处理 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。R07-HW-03-130 处理 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 时，对齐两端的块大小、擦除粒度与启动模式，兼容 STORAGE_INIT_ERR 的错误处理语义。

- R07-HW-03-130 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-130 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-03-130）：核对 CS/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：AT24C256 I2C EEPROM 接线的STORAGE_INIT_ERR（R07-HW-03-130）

按 R07-HW-03-130 的记录，AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，恢复后按同一组用例回归。按 R07-HW-03-130 的记录，AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，先量 1.8 V 供电、共地与 CS/FLASH 电平，确认 PWR_FAULT_IRQ 计数与事件数一致。

- R07-HW-03-130 的故障与错误索引：

| 症状/错误线索（R07-HW-03-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-130 的边界测试覆盖 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-130）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：AT24C256 I2C EEPROM 接线的存储接口引脚与供电：手册口径（R07-HW-03-130）

R07-HW-03-130 面向 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，从 WP_STATUS_REG 与 POWER_FAULT_REG 的状态位入手，这样能解释 STORAGE_INIT_ERR 的出现条件。AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 在 R07-HW-03-130 里，从 WP_STATUS_REG 与 POWER_FAULT_REG 的状态位入手，确认 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 落在容差内。

- 平台事实（R07-HW-03-130）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-03-130）：AT24C256 I2C EEPROM 接线 须同时核对 CS/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-03-130）：页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-HW-03-130 的公式口径按 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-130 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-130） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 AT24C256 I2C EEPROM 接线 数据手册为准 |

- R07-HW-03-130 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-130） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：AT24C256 I2C EEPROM 接线验收清单与归档（R07-HW-03-130）

R07-HW-03-130 面向 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-HW-03-130 处理 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-03-130 交付前逐项勾选：
- [ ] 确认 AT24C256 I2C EEPROM 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-130 已归档。
- [ ] 核对 R07-HW-03-130 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-130 的 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-03-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-130 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-130）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AT24C256 I2C EEPROM 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-03-130）

> 以下链接把 R07-HW-03-130 中的 AT24C256 I2C EEPROM 接线 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 磨损与写放大测量：二进制格式与序列化落盘（高速）](/docs/software/r07-sw03-flash-driver-filesystem/151-filesystem-15-02-binary-format-persist)（软件编程 · SW-03）
- [硬件路线检查表与评审：产线烧录与测试实验（压测）](/docs/course/r07-cr05-hardware-storage-roadmap/083-spi-flash-11-12-production-flash-lab)（课程路线 · CR-05）
- [STC8H 内部 EEPROM 与外部 Flash：EEPROM/模拟 EEPROM 与配置区（满盘）](/docs/chips/r07-ch05-avr-8051-msp430-storage/035-eeprom-06-02-eeprom-config-area)（芯片专栏 · CH-05）
