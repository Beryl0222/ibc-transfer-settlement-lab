# 数据说明

所有数据均为合成资料。每张表的首行为字段名。

本地中继记录的来源认证已在入库前完成，不连接节点或实现密码学证明。块确认深度是当前声明链头到该块的后继块个数，块和报告以到达时点可见。最早列出的父块是已信任锚点。出包链取方向决定，收件链必须是另一条链。收件与证明锚点可在不同区块。收件块须在锚点的祖先链上或与锚点相同，且严格早于超时高度。未收没有收件块，其证明锚点至少要到达超时高度。seen 仅表示收件观察，success 或 failure 是状态回执。首份可核实的终局回报一旦形成最终资产结果，后到互斥事实记录为需核对，已经生效的回退或到账不得再调拨。停用日只禁止所列路径 out 新包，已发包与针对旧凭证的 return 可继续。

## channels

- `path` 渠道全局 ID
- `source` 源链
- `target` 对侧链
- `native` 该路径原币
- `closed_at` 停止新包 UTC，空未停
- `src_depth` 源端确认深度
- `dst_depth` 目标确认深度

## opening_balances

- `chain` 账户所在链
- `owner` 持有人或 ESCROW
- `asset` 原币或路径凭证
- `path` 托管或凭证路径，原币普通余额留空
- `units` 数量

## blocks

- `arrival` 观察到的 UTC 时刻
- `chain` 链
- `height` 高度
- `hash` 区块哈希
- `parent` 直接父块
- `head` 观察源此刻声明是否为该链头

## packets

- `path` 路径
- `direction` out 或 return
- `sequence` 方向内序号
- `block` 发送块
- `at` 发送 UTC
- `sender` 发送方
- `receiver` 对侧接收方
- `units` 单位数
- `timeout_height` 对侧超时高度

## relay_reports

- `report` 外部证明记录号
- `known` UTC 到达
- `path` 路径
- `direction` 包方向
- `sequence` 包号
- `chain` 证明所在链
- `block` 锚定区块
- `outcome` seen、success、failure 或 absent
- `receipt_block` 原收件所在区块，absent 时留空
