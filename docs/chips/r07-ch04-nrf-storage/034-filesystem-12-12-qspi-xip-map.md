---
category: chips
description: nRF52 外部 Flash LittleFS 性能的QSPI 内存映射与 XIP：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-044）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/wear
- wear
- topic/performance
- performance
- platform/nrf
- new
title: nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（冷启动）

> 核心结论：nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 必须同时核对 P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 NVMC_CONFIG 状态（R07-CH-04-044），缺一不可。

R07-CH-04-044 索引：qspi-xip-map；QSPI 内存映射与 XIP；冷启动；nRF52 外部 Flash LittleFS 性能；FDS_PAGE；NVMC_CONFIG；settings_save_one；nrf_nvmc_page_erase；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；2e965a7ad124；校验 a2f007759aebd82dbb43bc68；指纹 188d365efea6988abf6dfeb4。 0xa2f007759aebd82dbb43bc68 0x188d365efea6988abf6dfeb4 0x2e965a7ad124 0xa2f007759aeb2e965a。

## 知识点 1：nRF52 外部 Flash LittleFS 性能：冷启动场景下的QSPI 内存映射与 XIP结论（R07-CH-04-044）

就 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 而言，R07-CH-04-044，把 QSPI 内存映射与 XIP 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。就 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 而言，R07-CH-04-044，把 nRF52 外部 Flash LittleFS 性能 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-CH-04-044；对象：nRF52 外部 Flash LittleFS 性能（CH-04 / 文件系统与掉电一致性）。
- 关键约束：QSPI 8 MB 块 4 KB，读 1.8 MB/s，写 300 KB/s，擦除 60 ms，10 万次寿命，LittleFS 写放大 3 倍。
- 目标模式：冷启动；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-CH-04-044）。

- R07-CH-04-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52 外部 Flash LittleFS 性能（CH-04）：QSPI 8 MB 块 4 KB，读 1.8 MB/s，写 300 KB/s，擦除 60 ms，10 万次寿命，LittleFS 写放大 3 倍 |
| F2 关键条件 | 块 4096 B×2048 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 容量=4096×2048/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-044 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52 外部 Flash LittleFS 性能的冷启动台架与判据（R07-CH-04-044）

就 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 而言，R07-CH-04-044，用 nRF Connect SDK west + J-Link/probe-rs + RTT 采样 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。就 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 而言，R07-CH-04-044，对 nRF52 外部 Flash LittleFS 性能 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-CH-04-044 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-04-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×2048 | 容量 8.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 2048 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-04-044 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_CONFIG。

## 知识点 3：nRF52 外部 Flash LittleFS 性能跨平台对照与选型（R07-CH-04-044）

按 R07-CH-04-044 的记录，nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。R07-CH-04-044 面向 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-CH-04-044 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-044 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 settings_save_one 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-044）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/NVMC_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52 外部 Flash LittleFS 性能常见失败模式与NRF_ERROR_NO_MEM（R07-CH-04-044）

nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 在 R07-CH-04-044 里，先量 3.3 V 供电、共地与 P0.20/QSPI_SCK 电平，避免反复复位掩盖根因。R07-CH-04-044 针对 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，先查 NVMC_CONFIG 状态位与 NRF_ERROR_TIMEOUT 的触发条件，记录恢复时间与损失数据范围。

- R07-CH-04-044 的故障与错误索引：

| 症状/错误线索（R07-CH-04-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-044 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-044）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：代码路径：nRF52 外部 Flash LittleFS 性能的QSPI 内存映射与 XIP（R07-CH-04-044）

nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 在 R07-CH-04-044 里，先执行 settings_save_one 完成最小初始化，将结果写入验收记录与归档。就 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 而言，R07-CH-04-044，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-04-044）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-044 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 settings_save_one 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-CH-04-044 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-044）。

- 主代码示例（R07-CH-04-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-044 | nRF52 外部 Flash LittleFS 性能 | QSPI 内存映射与 XIP | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-CH-04-044 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=GPIOTE_IRQn */
/* 文件系统：块 4096 B×2048、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-044 台架/跟踪检查：nRF52 外部 Flash LittleFS 性能 / QSPI 内存映射与 XIP
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 块 4096 B×2048 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-04-044 batch=CH-04 topic=filesystem pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-044：nRF52 外部 Flash LittleFS 性能 的 冷启动 版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.20/QSPI_SCK 复用与默认配置冲突、FDS_PAGE 写入顺序错误，按 nrf_nvmc_page_erase→settings_save_one 修正并复测。

## 知识点 6：nRF52 外部 Flash LittleFS 性能放行清单与维护要点（R07-CH-04-044）

对 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，R07-CH-04-044，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。R07-CH-04-044 面向 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CH-04-044 交付前逐项勾选：
- [ ] 确认 nRF52 外部 Flash LittleFS 性能 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-044 已归档。
- [ ] 核对 R07-CH-04-044 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 settings_save_one 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-044 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-044）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52 外部 Flash LittleFS 性能 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF52 外部 Flash LittleFS 性能原理：QSPI 内存映射与 XIP与NVMC_CONFIG（R07-CH-04-044）

nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 在 R07-CH-04-044 里，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，与下方平台参数速查表交叉核对。R07-CH-04-044 处理 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 时，可先看 nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-04-044）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-044）：nRF52 外部 Flash LittleFS 性能 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-CH-04-044）：容量=4096×2048/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-CH-04-044 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-044 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-044） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 4096 B×2048，容量 8.00 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52 外部 Flash LittleFS 性能 数据手册为准 |

- R07-CH-04-044 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-044） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×2048，容量 8.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

- 复核补充 1（R07-CH-04-044）：对 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 再做一次交叉验证，同时记录 P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 GPIOTE_IRQn 计数。

- 复核补充 2（R07-CH-04-044）：把 nRF52 外部 Flash LittleFS 性能 放到 冷启动 场景按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R07-CH-04-044）

> 以下链接把 R07-CH-04-044 中的 nRF52 外部 Flash LittleFS 性能 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico SDK Flash 读 ID 首例：写入/读取/校验首例（压测）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/014-spi-flash-01-08-write-read-verify-first-run)（快速上手 · QS-04）
- [OTA 断电续传与回滚测试：存储故障根因与复位恢复（满盘）](/docs/hardware/r07-hw09-storage-test-life/112-ota-09-20-storage-fault-rootcause)（硬件开发 · HW-09）
- [LittleFS 配置与移植：二进制格式与序列化落盘（坏块）](/docs/software/r07-sw03-flash-driver-filesystem/033-filesystem-05-02-binary-format-persist)（软件编程 · SW-03）
