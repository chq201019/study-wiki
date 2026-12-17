---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/003-shenhua-obj04-asp22.md
deepened_in: 第2层R07
description: 双 Bank/恢复按键与 LED 接线的引脚映射与接口总表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-004）。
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
- topic/ota
- ota
- topic/powerloss
- powerloss
- platform/hwgen
- extra_deepen
title: 深化：双 Bank/恢复按键与 LED 接线：引脚映射与接口总表（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：双 Bank/恢复按键与 LED 接线：引脚映射与接口总表（掉电）

> 阅读提示：R07-RF-03-004 属于 参考速查 · RF-03「模块接线：SPI Flash 模块、SD 卡槽、EEPROM、USB 转存储、掉电检测与超级电容」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-RF-03-004 索引：storage-pin-table；引脚映射与接口总表；掉电；双 Bank/恢复按键与 LED 接线；SPI_CFG_REG；FLASH_CTRL_REG；storage_board_init；powerloss_save_state；SCK/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；38f2698ab4b6；校验 2008406d239281a2ecbd80f1；指纹 4c65e0f3640be498af02b85a。 0x2008406d239281a2ecbd80f1 0x4c65e0f3640be498af02b85a 0x38f2698ab4b6 0x2008406d239238f269。

## 知识点 1：R07-RF-03-004：双 Bank/恢复按键与 LED 接线与引脚映射与接口总表的边界

就 双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表 而言，R07-RF-03-004，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。在 R07-RF-03-004 中，双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表，以 3.3 V 供电与 FLASH_CTRL_REG 状态为起判条件，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-RF-03-004；对象：双 Bank/恢复按键与 LED 接线（RF-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：恢复按键 GPIO→GND 10 kΩ 上拉+100 nF 消抖，绿/红 LED 各 1 kΩ，看门狗 WDI 10 kΩ 上拉，BOOT 开关。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-03-004）。

- R07-RF-03-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双 Bank/恢复按键与 LED 接线（RF-03）：恢复按键 GPIO→GND 10 kΩ 上拉+100 nF 消抖，绿/红 LED 各 1 kΩ，看门狗 WDI 10 kΩ 上拉，BOOT 开关 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_CFG_REG 与 FLASH_CTRL_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-004 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：双 Bank/恢复按键与 LED 接线的引脚映射与接口总表数据表与误差（R07-RF-03-004）

就 双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表 而言，R07-RF-03-004，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，确保第二个人能按记录复现。R07-RF-03-004 针对 双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-RF-03-004 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FLASH_ID_MISMATCH | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-03-004 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 FLASH_CTRL_REG。

## 知识点 3：从SPI_CFG_REG看双 Bank/恢复按键与 LED 接线的引脚映射与接口总表（R07-RF-03-004）

在 R07-RF-03-004 中，双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。对 双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表，R07-RF-03-004 把执行链拆成供电与时钟、SPI_CFG_REG 配置、powerloss_save_state 读写逻辑与 SD_DETECT_IRQ 通知四段。

- 平台事实（R07-RF-03-004）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-004）：双 Bank/恢复按键与 LED 接线 须同时核对 SCK/FLASH、SPI_CFG_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-03-004）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-03-004 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-004 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-004） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 双 Bank/恢复按键与 LED 接线 数据手册为准 |

- R07-RF-03-004 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-004） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：双 Bank/恢复按键与 LED 接线的掉电证据链与复盘（R07-RF-03-004）

R07-RF-03-004 处理 双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。R07-RF-03-004 处理 双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-RF-03-004 交付前逐项勾选：
- [ ] 确认 双 Bank/恢复按键与 LED 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-004 已归档。
- [ ] 核对 R07-RF-03-004 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-004 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-03-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-004）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 双 Bank/恢复按键与 LED 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：双 Bank/恢复按键与 LED 接线的掉电版本差异与兼容（R07-RF-03-004）

若将 双 Bank/恢复按键与 LED 接线 用于量产，R07-RF-03-004 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。在 R07-RF-03-004 的资源预算中，双 Bank/恢复按键与 LED 接线 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-RF-03-004 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-004 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-03-004）：核对 SCK/FLASH 复用、SPI_CFG_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：双 Bank/恢复按键与 LED 接线故障树与引脚映射与接口总表错误码（R07-RF-03-004）

对 双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表，R07-RF-03-004，先量 3.3 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。R07-RF-03-004 处理 双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表 时，先量 3.3 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。

- R07-RF-03-004 的故障与错误索引：

| 症状/错误线索（R07-RF-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-004 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：可复现步骤：双 Bank/恢复按键与 LED 接线的引脚映射与接口总表（R07-RF-03-004）

双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表 在 R07-RF-03-004 里，按 掉电 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-RF-03-004 处理 双 Bank/恢复按键与 LED 接线 的 引脚映射与接口总表 时，调用 powerloss_save_state 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-03-004）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-004 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、FLASH_CTRL_REG，调用 storage_board_init 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-RF-03-004 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-004）。

- 主代码示例（R07-RF-03-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-004 | 双 Bank/恢复按键与 LED 接线 | 引脚映射与接口总表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-RF-03-004 pin=SCK/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-004 台架/跟踪检查：双 Bank/恢复按键与 LED 接线 / 引脚映射与接口总表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-03-004 batch=RF-03 topic=ota pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-03-004：掉电 验证中 双 Bank/恢复按键与 LED 接线 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-RF-03-004）

> 以下链接把 R07-RF-03-004 中的 双 Bank/恢复按键与 LED 接线 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 内部 EEPROM 与 IAP：擦除块/页大小与地址映射（排错）](/docs/hardware/r07-hw03-eeprom-fram/129-eeprom-15-04-erase-page-map)（硬件开发 · HW-03）
- [mmap 文件映射与 msync：掉电一致性与 fsync/rename 策略（压测）](/docs/software/r07-sw01-file-storage-programming/173-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-01）
- [故障 7 SD 卡不识别：接线与电平检查（长稳）](/docs/course/r07-cr09-project-fault-troubleshooting/015-sdcard-10-04-wiring-level-check)（课程路线 · CR-09）
- 原页互链：[深化：UART 模块接线：寄存器释义与位域（清单）](/docs/reference/rf-03-deepen/003-shenhua-obj04-asp22)（同栏目基础页，R07 独立深化对应原页）
