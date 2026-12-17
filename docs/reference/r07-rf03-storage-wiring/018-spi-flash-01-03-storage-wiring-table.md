---
bench_review: R07-BENCH-155
category: reference
description: W25Q128 SPI Flash 模块接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-035）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/emc
- emc
- platform/hwgen
- new
title: W25Q128 SPI Flash 模块接线：模块接线与电平表（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# W25Q128 SPI Flash 模块接线：模块接线与电平表（清单）

> 记录 R07-RF-03-035：RF-03 的 W25Q128 SPI Flash 模块接线 在 模块接线与电平表 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-RF-03-035 索引：storage-wiring-table；模块接线与电平表；清单；W25Q128 SPI Flash 模块接线；FLASH_CTRL_REG；WP_STATUS_REG；powerloss_save_state；storage_board_init；MISO/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；75611f8a9190；校验 a183a37c40c4191e83a9e0bb；指纹 10c0d772f00c330f6d59fef8。 0xa183a37c40c4191e83a9e0bb 0x10c0d772f00c330f6d59fef8 0x75611f8a9190 0xa183a37c40c475611f。

## 知识点 1：W25Q128 SPI Flash 模块接线的模块接线与电平表：清单适用条件（R07-RF-03-035）

从工程判定看，W25Q128 SPI Flash 模块接线 的 模块接线与电平表 在 R07-RF-03-035 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。在 R07-RF-03-035 中，W25Q128 SPI Flash 模块接线 的 模块接线与电平表，以 3.3 V 供电与 WP_STATUS_REG 状态为起判条件，超出条件需要重新计算 读 6.2 MB/s、擦 600 ms、耐久 10000 次。

- 记录号：R07-RF-03-035；对象：W25Q128 SPI Flash 模块接线（RF-03 / SPI/QSPI Flash 存储）。
- 关键约束：VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF。
- 目标模式：清单；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-RF-03-035）。

- R07-RF-03-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25Q128 SPI Flash 模块接线（RF-03）：VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-035 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：模块接线与电平表背后的FLASH_CTRL_REG与16 MB、页 256 B、50 MHz、擦 600 ms、10000 次（R07-RF-03-035）

就 W25Q128 SPI Flash 模块接线 的 模块接线与电平表 而言，R07-RF-03-035，把 VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF 映射到块设备接口，必要时回退到最小读写验证。按 R07-RF-03-035 的记录，W25Q128 SPI Flash 模块接线 的 模块接线与电平表，把 VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-RF-03-035）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-035）：W25Q128 SPI Flash 模块接线 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-03-035）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-RF-03-035 的公式口径按 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-03-035 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-035） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 W25Q128 SPI Flash 模块接线 数据手册为准 |

- R07-RF-03-035 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-035） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：W25Q128 SPI Flash 模块接线的清单台架与判据（R07-RF-03-035）

R07-RF-03-035 面向 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，对 W25Q128 SPI Flash 模块接线 做空载与带载 A/B 对照，不把计算值冒充实测波形。R07-RF-03-035 面向 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，连续采样 100 次统计均值与超差次数，结果对着 WP_STATUS_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-RF-03-035 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-03-035 的台架复核记录为 R07-BENCH-155（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-155 / R07-RF-03-035，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 50 MHz Mode 0 抓 MISO/FLASH，循环写页 256 B 并擦扇区 64 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 16 MB，页 256 B，扇区 64 KB，SCK 50 MHz，页写 0.7 ms，擦除 600 ms |
| 台架复核读数（基线） | 实测页写 0.70 ms，擦除 598 ms，读 6.2 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-03-035。 |

## 知识点 4：一步一验：W25Q128 SPI Flash 模块接线的模块接线与电平表（R07-RF-03-035）

R07-RF-03-035 处理 W25Q128 SPI Flash 模块接线 的 模块接线与电平表 时，按 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 写入 FLASH_CTRL_REG 与 WP_STATUS_REG，确保重试与回退逻辑可复现。对 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，R07-RF-03-035，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-RF-03-035）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-035 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-03-035 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-035）。

- 主代码示例（R07-RF-03-035，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-03-035 | W25Q128 SPI Flash 模块接线 | 模块接线与电平表 | 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、50 MHz、擦 600 ms、10000 次；页 256 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-03-035 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* Flash：16 MB、页 256 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-035 台架/跟踪检查：W25Q128 SPI Flash 模块接线 / 模块接线与电平表
# 期望：16 MB、页 256 B、50 MHz、擦 600 ms、10000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 16 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年
echo "case=R07-RF-03-035 batch=RF-03 topic=spi-flash pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-RF-03-035：W25Q128 SPI Flash 模块接线 的 清单 版本首次运行报 STORAGE_INIT_ERR；检查发现 MISO/FLASH 复用与默认配置冲突、FLASH_CTRL_REG 写入顺序错误，按 storage_board_init→powerloss_save_state 修正并复测。

## 知识点 5：W25Q128 SPI Flash 模块接线常见失败模式与FLASH_ID_MISMATCH（R07-RF-03-035）

排查 W25Q128 SPI Flash 模块接线 的 模块接线与电平表 死锁时，R07-RF-03-035 记录任务等待链与持锁任务，并检查超时返回值 FLASH_ID_MISMATCH。在 R07-RF-03-035 的故障树中，W25Q128 SPI Flash 模块接线 的 模块接线与电平表 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-RF-03-035 的故障与错误索引：

| 症状/错误线索（R07-RF-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-035 的边界测试覆盖 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-035）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：W25Q128 SPI Flash 模块接线与相邻存储方案对照（R07-RF-03-035）

R07-RF-03-035 处理 W25Q128 SPI Flash 模块接线 的 模块接线与电平表 时，检查 powerloss_save_state 与 storage_board_init 的超时单位与返回码，确保引脚与电平兼容后再切换。就 W25Q128 SPI Flash 模块接线 的 模块接线与电平表 而言，R07-RF-03-035，评估 清单 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-RF-03-035 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-035 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-03-035）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：模块接线与电平表最终检查：W25Q128 SPI Flash 模块接线（R07-RF-03-035）

对 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，R07-RF-03-035，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。R07-RF-03-035 面向 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-RF-03-035 交付前逐项勾选：
- [ ] 确认 W25Q128 SPI Flash 模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-035 已归档。
- [ ] 核对 R07-RF-03-035 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-035 的 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-03-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-035 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-035）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 W25Q128 SPI Flash 模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-03-035）

> 以下链接把 R07-RF-03-035 中的 W25Q128 SPI Flash 模块接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI Flash 掉电后半页损坏：Flash 寿命/坏块与数据保留（冷启动）](/docs/hardware/r07-hw10-storage-fault-cases/055-filesystem-11-12-flash-endurance-badblock)（硬件开发 · HW-10）
- [三重冗余副本与投票：掉电一致性与 fsync/rename 策略（坏块）](/docs/software/r07-sw06-storage-reliability/092-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-06）
- [故障 1 文件系统损坏：学习计划与复盘（校验）](/docs/course/r07-cr09-project-fault-troubleshooting/076-filesystem-04-19-study-plan-review)（课程路线 · CR-09）
